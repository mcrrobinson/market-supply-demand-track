"""Real (CPIH-deflated) hourly pay growth by UK occupation, from ONS ASHE Table 14.

Signal: median gross hourly pay excluding overtime (Table 14.6a, "All" employees),
deflated by the April CPIH index (ASHE's reference date is April each year).

Three windows. ASHE switched occupation codes (SOC 2010 -> SOC 2020) in 2021:
    long:    2011 -> 2025   main ranking; only occupations that pass the continuity test
    soc2010: 2011 -> 2019   all SOC 2010 occupations (2020 skipped: COVID / furlough)
    soc2020: 2021 -> 2025   all SOC 2020 occupations (short; post-COVID; indicative only)

Continuity test (long window): ONS publishes no bridge across the 2021 code change, so an
occupation is carried across only if it has the same 4-digit code AND the same name in
2019 and 2021, and nothing jumps at the break: 2021-22 vs 2018-19 headcount within
0.75-1.33x, and pay relative to all employees within +/-10%. Results are written to
output/continuity_check.csv. The test is deliberately strict; a few occupations fail
because COVID moved their 2021 headcount, not because the definition changed.

For each 4-digit occupation we compute:
    real_cagr      compound annual real growth of median hourly pay (%)
    rel_cagr       real_cagr minus the same figure for all employees (pp/yr)
    rel_cagr_p75   the same for the 75th percentile vs the all-employee 75th percentile
    nlw_flag       start-year median within 25% of the minimum wage
    pay_basis      median | p75 (flagged, p75 >= SPILLOVER_GBP above the end-of-window NLW)
                   | policy-bound (flagged, even p75 pinned near the floor -> unranked)
    headline_rel   the ranking metric: rel_cagr or rel_cagr_p75 per pay_basis
    hours_rel_cagr growth of total paid hours (jobs x mean paid hours) vs all employees (pp/yr)
    jobs_cagr      compound annual growth in number of jobs (%); fallback quantity if hours missing
    ot_change      change in full-time mean paid overtime (hours/week) over the window
    ot_vs_all      full-time mean paid overtime at the end minus the all-employee figure
    quadrant       demand growing / supply leaving / oversupply / demand falling / policy-bound

Pay growth measures scarcity resolved through price; it misses scarcity held down by policy,
monopsony or migration (MAC 2019 found it barely tracks hard-to-fill vacancies). Hours and
overtime are the first companion signals for that.

Run:  uv run python analysis/real_pay.py
"""

from __future__ import annotations

import glob
import warnings
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

import visas

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "raw"
OUT = ROOT / "output"

WINDOWS = {"long": (2011, 2025), "soc2010": (2011, 2019), "soc2020": (2021, 2025)}
SOC_BREAK = (2019, 2021)  # last SOC 2010 year, first SOC 2020 year
JOBS_JUMP = (0.75, 1.33)  # continuity: allowed headcount ratio across the break
PAY_JUMP = (0.90, 1.10)   # continuity: allowed relative-pay ratio across the break
BASE_YEAR = 2025          # real pay expressed in April-2025 pounds
MIN_JOBS_K = 10           # drop occupations under 10k jobs at either endpoint
MAX_CV = 10              # keep medians ONS rates "reasonably precise" or better (CV <= 10%)
NLW_MARGIN = 1.25        # flag if start median < 1.25 x adult minimum wage
# Adult minimum wage in force each April (NMW 21+ until 2016, then NLW: 25+, 23+ from 2021, 21+ from 2024).
MIN_WAGE_APRIL = {2011: 5.93, 2012: 6.08, 2018: 7.83, 2019: 8.21, 2021: 8.91, 2022: 9.50,
                  2024: 11.44, 2025: 12.21}
# LPC-commissioned research: NLW spillovers reach roughly £2 above the floor. A p75 at least this far
# above the end-of-window minimum wage (base-year £) is treated as free of the policy effect.
SPILLOVER_GBP = 2.0
# Sponsored visa grants per 1,000 ASHE jobs per year at or above which migration is a material
# hiring channel (1% of the employee workforce recruited from abroad each year).
VISA_HIGH = 10
# Which visa snapshot each window uses (see analysis/visas.py): SOC 2010 codes 2021-23, SOC 2020 codes 2025.
VISA_RATES = {"long": ["visa_rate_21_23", "visa_rate_25"], "soc2010": ["visa_rate_21_23"],
              "soc2020": ["visa_rate_25"]}

# Chart tokens (dataviz reference palette, light surface).
SURFACE, INK, INK2, MUTED, GRID = "#fcfcfb", "#0b0b0b", "#52514e", "#898781", "#e6e5e1"
POS, NEG = "#2a78d6", "#e34948"   # diverging poles: above / below the all-employee benchmark

warnings.filterwarnings("ignore", message=".*xlrd engine is deprecated.*")


# Every ASHE Table 14 sheet shares one layout: description, code, jobs (thousand), median,
# annual % change, mean, annual % change, then percentiles 10,20,25,30,40,60,70,75,80,90.
COL = {"jobs_k": 2, "median": 3, "mean": 5, "p75": 14}


def _read_table(year: int, table: str, sheet: str, cols: dict[str, int]) -> tuple[pd.DataFrame, dict[str, float]]:
    """Read selected columns of one ASHE table/sheet. Returns (4-digit rows indexed by code, all-employee row)."""
    path = glob.glob(str(RAW / f"ashe14_{year}" / f"*{table}*"))
    if not path:
        raise FileNotFoundError(f"ASHE table {table} for {year} not found under {RAW}")
    raw = pd.read_excel(path[0], sheet_name=sheet, header=None, skiprows=5)
    df = pd.DataFrame({"desc": raw[0].astype(str).str.strip(), "code": raw[1]})
    for name, i in cols.items():
        df[name] = pd.to_numeric(raw[i], errors="coerce")  # 'x' (CV>20%) and '..' (disclosive) -> NaN
    all_row = df[df["desc"].str.lower() == "all employees"].iloc[0]
    df["code"] = df["code"].astype(str).str.strip().str.lstrip("'").str.replace(r"\.0$", "", regex=True)
    df = df[df["code"].str.fullmatch(r"\d{4}")].set_index("code")
    return df, {c: float(all_row[c]) for c in cols}


def load_year(year: int) -> tuple[pd.DataFrame, dict[str, float]]:
    """One year of ASHE by 4-digit occupation, plus the all-employee values.

    Columns: desc, jobs_k, median and p75 hourly pay excl. overtime (14.6a; blanked when ONS
    CV > MAX_CV), mean_hours = mean total paid hours/week (14.9a), ot_ft = mean paid overtime
    hours/week for full-time employees (14.11a; 'x'-suppressed cells only).
    """
    pay, allv = _read_table(year, "14.6a", "All", {k: COL[k] for k in ("jobs_k", "median", "p75")})
    cv, _ = _read_table(year, "14.6b", "All", {"median": COL["median"], "p75": COL["p75"]})
    for c in ("median", "p75"):
        pay.loc[~(cv[c].reindex(pay.index) <= MAX_CV), c] = float("nan")

    hours, all_h = _read_table(year, "14.9a", "All", {"mean_hours": COL["mean"]})
    ot, all_ot = _read_table(year, "14.11a", "Full-Time", {"ot_ft": COL["mean"]})
    df = pay.join(hours["mean_hours"]).join(ot["ot_ft"])
    allv |= all_h | all_ot
    return df, allv


def load_cpih_april() -> dict[int, float]:
    df = pd.read_csv(RAW / "cpih_l522.csv", header=None, names=["period", "value"], skiprows=8)
    apr = df[df["period"].str.fullmatch(r"\d{4} APR", na=False)]
    return {int(p[:4]): float(v) for p, v in zip(apr["period"], apr["value"])}


def cagr(start: pd.Series | float, end: pd.Series | float, years: float):
    return ((end / start) ** (1 / years) - 1) * 100


METRICS = ["jobs_k", "median", "real", "real_p75", "total_hours", "ot_ft"]


def _endpoint(years: tuple[int, ...], cpih: dict[int, float]) -> tuple[pd.DataFrame, dict[str, float]]:
    """Average of several years per occupation, plus the same for all employees.

    real / real_p75 = median / p75 hourly pay in base-year £ (each year deflated before averaging);
    total_hours = jobs x mean paid hours (thousand hours/week); ot_ft = full-time mean overtime.
    Averaging endpoints damps the sampling noise in small 4-digit occupations. A metric is kept
    only if present in every endpoint year, so one odd year never becomes the endpoint alone.
    """
    frames, alls = [], []
    for y in years:
        d, a = load_year(y)
        defl = cpih[BASE_YEAR] / cpih[y]
        frames.append(d.assign(real=d["median"] * defl, real_p75=d["p75"] * defl,
                               total_hours=d["jobs_k"] * d["mean_hours"]))
        alls.append({"real": a["median"] * defl, "real_p75": a["p75"] * defl, "jobs_k": a["jobs_k"],
                     "total_hours": a["jobs_k"] * a["mean_hours"], "ot_ft": a["ot_ft"]})
    g = pd.concat(frames).groupby(level=0)
    out = g[METRICS].mean().where(g[METRICS].count() == len(years))
    out.insert(0, "desc", g["desc"].last())
    out = out.dropna(subset=["real"])  # the median is required; the other metrics are optional
    return out, {k: sum(a[k] for a in alls) / len(alls) for k in alls[0]}


def continuity_check(cpih: dict[int, float]) -> pd.DataFrame:
    """Which occupations can be compared straight across the 2021 SOC change? See module docstring."""
    last10, first20 = SOC_BREAK
    names10, names20 = load_year(last10)[0]["desc"], load_year(first20)[0]["desc"]
    norm = lambda x: "".join(ch for ch in str(x).lower() if ch.isalpha())
    pre, all_pre = _endpoint((last10 - 1, last10), cpih)
    post, all_post = _endpoint((first20, first20 + 1), cpih)

    df = pd.DataFrame(index=names10.index.intersection(names20.index))
    df["occupation"] = names20.reindex(df.index)
    df["same_name"] = [norm(names10[c]) == norm(names20[c]) for c in df.index]
    df["jobs_ratio"] = post["jobs_k"].reindex(df.index) / pre["jobs_k"].reindex(df.index)
    df["rel_pay_ratio"] = ((post["real"].reindex(df.index) / pre["real"].reindex(df.index))
                           / (all_post["real"] / all_pre["real"]))
    df["passes"] = (df["same_name"] & df["jobs_ratio"].between(*JOBS_JUMP)
                    & df["rel_pay_ratio"].between(*PAY_JUMP))
    df["reason"] = "ok"
    df.loc[~df["rel_pay_ratio"].between(*PAY_JUMP), "reason"] = "pay jumps at break"
    df.loc[~df["jobs_ratio"].between(*JOBS_JUMP), "reason"] = "headcount jumps at break"
    df.loc[df["jobs_ratio"].isna() | df["rel_pay_ratio"].isna(), "reason"] = "missing / imprecise data"
    df.loc[~df["same_name"], "reason"] = "renamed (definition likely changed)"
    return df.round(3).sort_values(["passes", "occupation"], ascending=[False, True])


def analyse_window(name: str, y0: int, y1: int, cpih: dict[int, float],
                   codes: pd.Index | None = None) -> pd.DataFrame:
    start_years, end_years = (y0, y0 + 1), (y1 - 1, y1)
    a, all0 = _endpoint(start_years, cpih)
    b, all1 = _endpoint(end_years, cpih)
    n = (sum(end_years) - sum(start_years)) / 2   # years between endpoint mid-points
    s, e = f"{y0}_{str(y0 + 1)[2:]}", f"{y1 - 1}_{str(y1)[2:]}"

    df = a.merge(b.drop(columns="desc"), left_index=True, right_index=True, suffixes=(f"_{s}", f"_{e}"))
    df = df.rename(columns={f"desc": "occupation", f"desc_{s}": "occupation"})
    if codes is not None:
        df = df[df.index.isin(codes)]
    df = df.dropna(subset=[f"real_{s}", f"real_{e}", f"jobs_k_{s}", f"jobs_k_{e}"])
    df = df[(df[f"jobs_k_{s}"] >= MIN_JOBS_K) & (df[f"jobs_k_{e}"] >= MIN_JOBS_K)]

    col = lambda m, end: df[f"{m}_{e if end else s}"]
    bench = cagr(all0["real"], all1["real"], n)
    bench_p75 = cagr(all0["real_p75"], all1["real_p75"], n)

    # Pay: median vs market, and p75 vs market (p75 sits above the minimum-wage spillover zone).
    df["real_cagr"] = cagr(col("real", 0), col("real", 1), n)
    df["rel_cagr"] = df["real_cagr"] - bench
    df["rel_cagr_p75"] = cagr(col("real_p75", 0), col("real_p75", 1), n) - bench_p75
    df["nlw_flag"] = col("median", 0) < NLW_MARGIN * MIN_WAGE_APRIL[y0]
    # Headline: a minimum-wage-flagged occupation is judged on p75, but only if its p75 has escaped
    # the NLW spillover zone (>= SPILLOVER_GBP above the floor at the end). If even p75 is pinned near
    # the floor, pay cannot reveal scarcity at all: mark it policy-bound and leave it unranked.
    nlw_end = sum(MIN_WAGE_APRIL[y] * cpih[BASE_YEAR] / cpih[y] for y in end_years) / len(end_years)
    df["p75_above_nlw"] = col("real_p75", 1) - nlw_end
    use_p75 = df["nlw_flag"] & (df["p75_above_nlw"] >= SPILLOVER_GBP)
    bound = df["nlw_flag"] & ~use_p75
    df["pay_basis"] = "median"
    df.loc[use_p75, "pay_basis"] = "p75"
    df.loc[bound, "pay_basis"] = "policy-bound"
    df["headline_rel"] = df["rel_cagr_p75"].where(use_p75, df["rel_cagr"]).mask(bound)

    # Quantity: total paid hours (captures part-timers working more), with headcount as fallback.
    df["jobs_cagr"] = cagr(col("jobs_k", 0), col("jobs_k", 1), n)
    df["hours_rel_cagr"] = cagr(col("total_hours", 0), col("total_hours", 1), n) \
        - cagr(all0["total_hours"], all1["total_hours"], n)
    df["jobs_rel_cagr"] = df["jobs_cagr"] - cagr(all0["jobs_k"], all1["jobs_k"], n)  # fallback only
    qty = df["hours_rel_cagr"].fillna(df["jobs_rel_cagr"])

    # Overtime: full-time mean paid overtime hours/week, change over window and gap vs all employees.
    df["ot_change"] = col("ot_ft", 1) - col("ot_ft", 0)
    df["ot_vs_all"] = col("ot_ft", 1) - all1["ot_ft"]

    up, grow = df["headline_rel"] > 0, qty > 0
    df["quadrant"] = "demand falling"
    df.loc[up & grow, "quadrant"] = "demand growing"
    df.loc[up & ~grow, "quadrant"] = "supply leaving"
    df.loc[~up & grow, "quadrant"] = "oversupply / easy entry"
    df.loc[bound, "quadrant"] = "policy-bound"
    df["qty"] = qty

    df = df.sort_values("headline_rel", ascending=False, na_position="last").round(2)
    df.attrs.update(name=name, y0=y0, y1=y1, bench=bench, bench_p75=bench_p75, end_col=f"jobs_k_{e}",
                    label=f"{y0}–{str(y0 + 1)[2:]} to {y1 - 1}–{str(y1)[2:]}")
    return df


def visa_rates() -> pd.DataFrame:
    """Sponsored visa grants per 1,000 ASHE jobs, per 4-digit code, for both snapshots.

    visa_rate_* = Skilled Worker + Health and Care Worker grants; seasonal_rate_* = Seasonal Worker
    grants (quota-set, reported but not used in the migration_substitute flag).

    SOC 2010 grants (2021-23 average) are divided by ASHE 2019 jobs, the last SOC 2010 year;
    SOC 2020 grants (2025) by ASHE 2025 jobs. Occupations with jobs but no grants get 0.
    For long-window occupations the code means the same thing in both frames (continuity test).
    """
    v = visas.load()
    out = {}
    for frame, year, col in (("soc2010", SOC_BREAK[0], "visa_rate_21_23"), ("soc2020", 2025, "visa_rate_25")):
        jobs = load_year(year)[0]["jobs_k"]
        f = v[v["frame"] == frame].set_index("code")
        out[col] = (f["grants_pa"].reindex(jobs.index).fillna(0) / jobs).where(jobs > 0)
        out[col.replace("visa", "seasonal")] = (f["seasonal_pa"].reindex(jobs.index).fillna(0) / jobs).where(jobs > 0)
    return pd.DataFrame(out)


def add_visas(df: pd.DataFrame, rates: pd.DataFrame) -> pd.DataFrame:
    cols = VISA_RATES[df.attrs["name"]]
    attrs = df.attrs
    df = df.join(rates[cols + [c.replace("visa", "seasonal") for c in cols]])
    df.attrs = attrs
    peak = df[cols].max(axis=1)
    # Migration standing in for a pay rise: heavy sponsored recruitment while pay lags the market
    # (or is pinned to the minimum wage).
    lagging = (df["headline_rel"] <= 0) | (df["pay_basis"] == "policy-bound")
    df["migration_substitute"] = (peak >= VISA_HIGH) & lagging
    return df.round(2)


def _style(ax):
    ax.set_facecolor(SURFACE)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color(MUTED)
    ax.tick_params(colors=INK2, labelsize=8, length=0)
    ax.grid(axis="x", color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)


def chart_ranking(df: pd.DataFrame, k: int = 15) -> Path:
    label, bench = df.attrs["label"], df.attrs["bench"]
    ranked = df.dropna(subset=["headline_rel"])
    n_bound = int((df["pay_basis"] == "policy-bound").sum())
    sel = pd.concat([ranked.head(k), ranked.tail(k)]).iloc[::-1]
    labels = [o if len(o) <= 48 else o[:46] + "…" for o in sel["occupation"]]

    fig, ax = plt.subplots(figsize=(10, 9.5), facecolor=SURFACE)
    _style(ax)
    colors = [POS if v > 0 else NEG for v in sel["headline_rel"]]
    bars = ax.barh(range(len(sel)), sel["headline_rel"], color=colors, height=0.72,
                   edgecolor=SURFACE, linewidth=1)
    for bar, basis in zip(bars, sel["pay_basis"]):
        if basis == "p75":
            bar.set_hatch("////")
            bar.set_edgecolor(SURFACE)
    marks = ["  † p75" if b == "p75" else "" for b in sel["pay_basis"]]
    ax.set_yticks(range(len(sel)), [l + m for l, m in zip(labels, marks)])
    ax.axvline(0, color=MUTED, linewidth=1)
    ax.axhline(k - 0.5, color=GRID, linewidth=1, linestyle="--")
    ax.set_xlabel("Real hourly pay growth relative to all employees (percentage points per year)", color=INK2, fontsize=9)
    fig.suptitle(f"Occupations beating and lagging the market, {label}", x=0.02, ha="left",
                 color=INK, fontsize=13, fontweight="bold")
    fig.text(0.02, 0.935,
             f"Top and bottom {k} UK occupations by median hourly pay (excl. overtime), CPIH-deflated, "
             f"2-year averaged endpoints.\nAll-employee benchmark: {bench:+.2f}% real per year (median), "
             f"{df.attrs['bench_p75']:+.2f}% (75th percentile).\n"
             "† p75 (hatched) = started near the minimum wage, so ranked on 75th-percentile pay, which is clear of "
             f"the minimum-wage spillover zone.\n{n_bound} policy-bound occupations (even p75 within £{SPILLOVER_GBP:.0f} "
             "of the minimum wage) are not ranked: pay there cannot reveal scarcity.\n"
             "Source: ONS ASHE Table 14.6a; ONS CPIH (L522).",
             ha="left", va="top", color=INK2, fontsize=8)
    fig.tight_layout(rect=(0, 0, 1, 0.86))
    path = OUT / f"ranking_{df.attrs['name']}.png"
    fig.savefig(path, dpi=150, facecolor=SURFACE)
    plt.close(fig)
    return path


def chart_quadrants(df: pd.DataFrame, n_label: int = 6) -> Path:
    label, end_col = df.attrs["label"], df.attrs["end_col"]
    fig, ax = plt.subplots(figsize=(10, 7), facecolor=SURFACE)
    _style(ax)
    ax.grid(axis="both", color=GRID, linewidth=0.8)
    ax.spines["left"].set_visible(True)
    ax.spines["left"].set_color(MUTED)
    ax.axvline(0, color=MUTED, linewidth=1)
    ax.axhline(0, color=MUTED, linewidth=1)
    clip = df[df["qty"].between(-15, 15) & df["headline_rel"].notna()]  # keep reclassification artefacts from wrecking the scale
    ax.scatter(clip["headline_rel"], clip["qty"], s=22, color=POS, alpha=0.55,
               edgecolor=SURFACE, linewidth=0.8)

    # Label the most extreme points in each quadrant, largest occupations first.
    for q, g in clip.groupby("quadrant"):
        g = g.assign(score=g["headline_rel"].abs() * g[end_col] ** 0.5).nlargest(2, "score")
        for _, r in g.iterrows():
            right = r["headline_rel"] > 0.5 * clip["headline_rel"].max()  # near the right edge: label leftwards
            ax.annotate(r["occupation"][:34], (r["headline_rel"], r["qty"]), fontsize=7, color=INK2,
                        xytext=(-4 if right else 4, 3), textcoords="offset points",
                        ha="right" if right else "left")

    xmax, ymax = ax.get_xlim()[1], ax.get_ylim()[1]
    xmin, ymin = ax.get_xlim()[0], ax.get_ylim()[0]
    kw = dict(fontsize=9, color=MUTED, fontweight="bold")
    ax.text(xmax, ymax, "Demand growing\npay ↑ hours ↑", ha="right", va="top", **kw)
    ax.text(xmax, ymin, "Supply leaving\npay ↑ hours ↓", ha="right", va="bottom", **kw)
    ax.text(xmin, ymax, "Oversupply / easy entry\npay ↓ hours ↑", ha="left", va="top", **kw)
    ax.text(xmin, ymin, "Demand falling\npay ↓ hours ↓", ha="left", va="bottom", **kw)

    ax.set_xlabel("Real hourly pay growth relative to all employees (pp per year; p75 for † rows)", color=INK2, fontsize=9)
    ax.set_ylabel("Total paid hours growth relative to all employees (pp per year)", color=INK2, fontsize=9)
    fig.suptitle(f"Pay vs hours worked by occupation, {label}", x=0.02, ha="left",
                 color=INK, fontsize=13, fontweight="bold")
    fig.text(0.02, 0.935, f"{len(clip)} UK 4-digit occupations with ≥{MIN_JOBS_K}k jobs (policy-bound excluded), 2-year averaged endpoints. "
             "Total paid hours = jobs × mean paid hours.\nSource: ONS ASHE Tables 14.6a, 14.9a; ONS CPIH (L522).", ha="left", va="top", color=INK2, fontsize=8)
    fig.tight_layout(rect=(0, 0, 1, 0.91))
    path = OUT / f"quadrants_{df.attrs['name']}.png"
    fig.savefig(path, dpi=150, facecolor=SURFACE)
    plt.close(fig)
    return path


def chart_visas(df: pd.DataFrame) -> Path:
    """Sponsored visa intensity against relative pay growth (window's first visa snapshot)."""
    rate = VISA_RATES[df.attrs["name"]][0]
    snap = "2021–23 (SOC 2010 codes)" if rate.endswith("21_23") else "2025 (SOC 2020 codes)"
    d = df.dropna(subset=["headline_rel", rate])
    fig, ax = plt.subplots(figsize=(10, 7), facecolor=SURFACE)
    _style(ax)
    ax.grid(axis="both", color=GRID, linewidth=0.8)
    ax.spines["left"].set_visible(True)
    ax.spines["left"].set_color(MUTED)
    ax.set_yscale("symlog", linthresh=1)
    ax.axvline(0, color=MUTED, linewidth=1)
    ax.axhline(VISA_HIGH, color=MUTED, linewidth=1, linestyle="--")
    flag = d["migration_substitute"]
    ax.scatter(d.loc[~flag, "headline_rel"], d.loc[~flag, rate], s=22, color=POS, alpha=0.45,
               edgecolor=SURFACE, linewidth=0.8, label="Other occupations")
    ax.scatter(d.loc[flag, "headline_rel"], d.loc[flag, rate], s=34, color=NEG, alpha=0.9,
               edgecolor=SURFACE, linewidth=0.8, label="Migration standing in for pay (≥10 visas, pay lagging)")
    # Label the heaviest visa users. Lagging-pay labels are stacked in a column on the left with
    # leader lines (the points cluster too tightly for offsets); positive-pay ones sit to the right.
    hi = d[d[rate] >= VISA_HIGH]
    left = hi[hi["headline_rel"] <= 0].nlargest(6, rate)
    x_col = d["headline_rel"].min() + 0.35 * (0 - d["headline_rel"].min())
    y_top = hi[rate].max() * 1.1
    for k, (_, r) in enumerate(left.iterrows()):
        ax.annotate(r["occupation"][:34], (r["headline_rel"], r[rate]), xytext=(x_col, y_top * 0.72 ** k),
                    textcoords="data", fontsize=7, color=INK2, ha="right", va="center",
                    arrowprops=dict(arrowstyle="-", color=MUTED, linewidth=0.6, shrinkA=2, shrinkB=3))
    for k, (_, r) in enumerate(hi[hi["headline_rel"] > 0].nlargest(4, rate).iterrows()):
        ax.annotate(r["occupation"][:30], (r["headline_rel"], r[rate]), fontsize=7, color=INK2,
                    xytext=(5, (6, -11)[k % 2]), textcoords="offset points", ha="left")
    ax.legend(loc="lower left", fontsize=8, frameon=False, labelcolor=INK2)
    ax.set_xlabel("Real hourly pay growth relative to all employees (pp per year; p75 for † rows)", color=INK2, fontsize=9)
    ax.set_ylabel("Skilled + Health & Care visa grants per 1,000 employee jobs per year (log scale)", color=INK2, fontsize=9)
    fig.suptitle(f"Sponsored migration vs pay, {df.attrs['label']}", x=0.02, ha="left",
                 color=INK, fontsize=13, fontweight="bold")
    fig.text(0.02, 0.935, f"Visa grants {snap}, entry clearance only (in-country switches excluded). Dashed line = "
             f"{VISA_HIGH} per 1,000 jobs.\nPolicy-bound occupations excluded. Source: Home Office sponsored work "
             "visas by occupation; ONS ASHE; ONS CPIH.", ha="left", va="top", color=INK2, fontsize=8)
    fig.tight_layout(rect=(0, 0, 1, 0.91))
    path = OUT / f"visas_{df.attrs['name']}.png"
    fig.savefig(path, dpi=150, facecolor=SURFACE)
    plt.close(fig)
    return path


def main() -> None:
    OUT.mkdir(exist_ok=True)
    cpih = load_cpih_april()
    cols = ["occupation", "headline_rel", "pay_basis", "rel_cagr", "hours_rel_cagr", "ot_vs_all", "ot_change", "quadrant"]
    rates = visa_rates()
    cont = continuity_check(cpih)
    cont.to_csv(OUT / "continuity_check.csv")
    print(f"Continuity across SOC change: {int(cont['passes'].sum())} of {len(cont)} shared codes pass")
    print(cont["reason"].value_counts().to_string())
    for name, (y0, y1) in WINDOWS.items():
        codes = cont.index[cont["passes"]] if y0 < SOC_BREAK[1] <= y1 else None
        df = add_visas(analyse_window(name, y0, y1, cpih, codes), rates)
        df.to_csv(OUT / f"real_pay_{name}.csv")
        chart_ranking(df)
        chart_quadrants(df)
        chart_visas(df)

        print(f"\n=== {name}: {df.attrs['label']}  ({len(df)} occupations, "
              f"all-employee real growth {df.attrs['bench']:+.2f}%/yr) ===")
        print(df["quadrant"].value_counts().to_string())
        print("\nTop 10 vs market:")
        print(df.head(10)[cols].to_string())
        print("\nPolicy-bound (unranked):", ", ".join(df.loc[df["pay_basis"] == "policy-bound", "occupation"]))
        print("\nMigration standing in for pay (visa rate >= %d per 1,000 jobs, pay lagging):" % VISA_HIGH,
              ", ".join(df.loc[df["migration_substitute"], "occupation"]) or "none")
        print("\nBottom 10 vs market:")
        print(df.dropna(subset=["headline_rel"]).tail(10)[cols].to_string())
    print(f"\nWrote CSVs and charts to {OUT}")


if __name__ == "__main__":
    main()
