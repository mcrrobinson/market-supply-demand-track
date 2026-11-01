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
                   -> the scarcity signal: beating the market, not just inflation
    jobs_cagr      compound annual growth in number of jobs (%)
    quadrant       demand growing / supply leaving / oversupply / demand falling
    nlw_flag       start-year median within 25% of the minimum wage: growth there is
                   at least partly policy (NLW uprating), not market scarcity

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
# Adult minimum wage in force in April of the start year (NMW 21+ in 2011, NLW 23+ in 2021).
MIN_WAGE_APRIL = {2011: 5.93, 2021: 8.91}

# Chart tokens (dataviz reference palette, light surface).
SURFACE, INK, INK2, MUTED, GRID = "#fcfcfb", "#0b0b0b", "#52514e", "#898781", "#e6e5e1"
POS, NEG = "#2a78d6", "#e34948"   # diverging poles: above / below the all-employee benchmark

warnings.filterwarnings("ignore", message=".*xlrd engine is deprecated.*")


def load_year(year: int) -> tuple[pd.DataFrame, float]:
    """Return (4-digit occupations [code, desc, jobs_k, median], all-employee median)."""
    path = glob.glob(str(RAW / f"ashe14_{year}" / "*14.6a*"))
    if not path:
        raise FileNotFoundError(f"ASHE table 14.6a for {year} not found under {RAW}")
    df = pd.read_excel(path[0], sheet_name="All", header=None, skiprows=5, usecols=range(4))
    df.columns = ["desc", "code", "jobs_k", "median"]
    df["desc"] = df["desc"].astype(str).str.strip()
    all_median = float(df.loc[df["desc"].str.lower() == "all employees", "median"].iloc[0])

    df = _clean_codes(df)
    for c in ("jobs_k", "median"):
        df[c] = pd.to_numeric(df[c], errors="coerce")  # 'x' (CV>20%) and '..' (disclosive) -> NaN

    # Coefficient of variation of the median (table 14.6b, same layout). Blank out imprecise medians.
    cv_path = glob.glob(str(RAW / f"ashe14_{year}" / "*14.6b*"))[0]
    cv = pd.read_excel(cv_path, sheet_name="All", header=None, skiprows=5, usecols=range(4))
    cv.columns = ["desc", "code", "jobs_cv", "median_cv"]
    cv = _clean_codes(cv).set_index("code")["median_cv"]
    df = df.set_index("code")
    df["median_cv"] = pd.to_numeric(cv.reindex(df.index), errors="coerce")
    df.loc[~(df["median_cv"] <= MAX_CV), "median"] = float("nan")
    return df, all_median


def _clean_codes(df: pd.DataFrame) -> pd.DataFrame:
    df["code"] = df["code"].astype(str).str.strip().str.lstrip("'").str.replace(r"\.0$", "", regex=True)
    return df[df["code"].str.fullmatch(r"\d{4}")].copy()


def load_cpih_april() -> dict[int, float]:
    df = pd.read_csv(RAW / "cpih_l522.csv", header=None, names=["period", "value"], skiprows=8)
    apr = df[df["period"].str.fullmatch(r"\d{4} APR", na=False)]
    return {int(p[:4]): float(v) for p, v in zip(apr["period"], apr["value"])}


def cagr(start: pd.Series | float, end: pd.Series | float, years: float):
    return ((end / start) ** (1 / years) - 1) * 100


def _endpoint(years: tuple[int, ...], cpih: dict[int, float]) -> tuple[pd.DataFrame, float]:
    """Average of several years: real median (base-year £), jobs, nominal median; plus all-employee real median.

    Each year is deflated before averaging. Averaging endpoints damps the sampling noise
    in small 4-digit occupations, which a single year exposes badly.
    """
    frames, alls = [], []
    for y in years:
        d, all_med = load_year(y)
        defl = cpih[BASE_YEAR] / cpih[y]
        frames.append(d.assign(real=d["median"] * defl))
        alls.append(all_med * defl)
    stacked = pd.concat(frames)
    # Require a usable median in every endpoint year, otherwise one odd year becomes the endpoint.
    complete = stacked.groupby(level=0)["real"].count() == len(years)
    stacked = stacked[stacked.index.isin(complete[complete].index)]
    out = stacked.groupby(level=0).agg(desc=("desc", "last"), jobs_k=("jobs_k", "mean"),
                                       median=("median", "mean"), real=("real", "mean"))
    return out, sum(alls) / len(alls)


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
    df["rel_pay_ratio"] = (post["real"].reindex(df.index) / pre["real"].reindex(df.index)) / (all_post / all_pre)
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

    bench = cagr(all0, all1, n)
    df["real_cagr"] = cagr(df[f"real_{s}"], df[f"real_{e}"], n)
    df["rel_cagr"] = df["real_cagr"] - bench
    df["jobs_cagr"] = cagr(df[f"jobs_k_{s}"], df[f"jobs_k_{e}"], n)
    df["nlw_flag"] = df[f"median_{s}"] < NLW_MARGIN * MIN_WAGE_APRIL[y0]

    up, grow = df["rel_cagr"] > 0, df["jobs_cagr"] > 0
    df["quadrant"] = "demand falling"
    df.loc[up & grow, "quadrant"] = "demand growing"
    df.loc[up & ~grow, "quadrant"] = "supply leaving"
    df.loc[~up & grow, "quadrant"] = "oversupply / easy entry"

    df = df.sort_values("rel_cagr", ascending=False).round(2)
    df.attrs.update(name=name, y0=y0, y1=y1, bench=bench, end_col=f"jobs_k_{e}",
                    label=f"{y0}–{str(y0 + 1)[2:]} to {y1 - 1}–{str(y1)[2:]}")
    return df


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
    sel = pd.concat([df.head(k), df.tail(k)]).iloc[::-1]
    labels = [o if len(o) <= 48 else o[:46] + "…" for o in sel["occupation"]]

    fig, ax = plt.subplots(figsize=(10, 9.5), facecolor=SURFACE)
    _style(ax)
    colors = [POS if v > 0 else NEG for v in sel["rel_cagr"]]
    bars = ax.barh(range(len(sel)), sel["rel_cagr"], color=colors, height=0.72,
                   edgecolor=SURFACE, linewidth=1)
    for bar, flag in zip(bars, sel["nlw_flag"]):
        if flag:
            bar.set_hatch("////")
            bar.set_edgecolor(SURFACE)
    ax.set_yticks(range(len(sel)), [l + ("  †" if f else "") for l, f in zip(labels, sel["nlw_flag"])])
    ax.axvline(0, color=MUTED, linewidth=1)
    ax.axhline(k - 0.5, color=GRID, linewidth=1, linestyle="--")
    ax.set_xlabel("Real hourly pay growth relative to all employees (percentage points per year)", color=INK2, fontsize=9)
    fig.suptitle(f"Occupations beating and lagging the market, {label}", x=0.02, ha="left",
                 color=INK, fontsize=13, fontweight="bold")
    fig.text(0.02, 0.935,
             f"Top and bottom {k} UK occupations by median hourly pay (excl. overtime), CPIH-deflated, "
             f"2-year averaged endpoints.\nAll-employee benchmark: {bench:+.2f}% real per year.  "
             "† hatched = started within 25% of the minimum wage, so growth is partly policy-driven.\n"
             "Source: ONS ASHE Table 14.6a; ONS CPIH (L522).",
             ha="left", va="top", color=INK2, fontsize=8)
    fig.tight_layout(rect=(0, 0, 1, 0.89))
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
    clip = df[df["jobs_cagr"].between(-15, 15)]  # keep reclassification artefacts from wrecking the scale
    ax.scatter(clip["rel_cagr"], clip["jobs_cagr"], s=22, color=POS, alpha=0.55,
               edgecolor=SURFACE, linewidth=0.8)

    # Label the most extreme points in each quadrant, largest occupations first.
    for q, g in clip.groupby("quadrant"):
        g = g.assign(score=g["rel_cagr"].abs() * g[end_col] ** 0.5).nlargest(2, "score")
        for _, r in g.iterrows():
            right = r["rel_cagr"] > 0.5 * clip["rel_cagr"].max()  # near the right edge: label leftwards
            ax.annotate(r["occupation"][:34], (r["rel_cagr"], r["jobs_cagr"]), fontsize=7, color=INK2,
                        xytext=(-4 if right else 4, 3), textcoords="offset points",
                        ha="right" if right else "left")

    xmax, ymax = ax.get_xlim()[1], ax.get_ylim()[1]
    xmin, ymin = ax.get_xlim()[0], ax.get_ylim()[0]
    kw = dict(fontsize=9, color=MUTED, fontweight="bold")
    ax.text(xmax, ymax, "Demand growing\npay ↑ jobs ↑", ha="right", va="top", **kw)
    ax.text(xmax, ymin, "Supply leaving\npay ↑ jobs ↓", ha="right", va="bottom", **kw)
    ax.text(xmin, ymax, "Oversupply / easy entry\npay ↓ jobs ↑", ha="left", va="top", **kw)
    ax.text(xmin, ymin, "Demand falling\npay ↓ jobs ↓", ha="left", va="bottom", **kw)

    ax.set_xlabel("Real hourly pay growth relative to all employees (pp per year)", color=INK2, fontsize=9)
    ax.set_ylabel("Growth in number of jobs (% per year)", color=INK2, fontsize=9)
    fig.suptitle(f"Pay vs headcount by occupation, {label}", x=0.02, ha="left",
                 color=INK, fontsize=13, fontweight="bold")
    fig.text(0.02, 0.935, f"{len(clip)} UK 4-digit occupations with ≥{MIN_JOBS_K}k jobs, 2-year averaged endpoints. "
             "Source: ONS ASHE Table 14.6a; ONS CPIH (L522).", ha="left", va="top", color=INK2, fontsize=8)
    fig.tight_layout(rect=(0, 0, 1, 0.92))
    path = OUT / f"quadrants_{df.attrs['name']}.png"
    fig.savefig(path, dpi=150, facecolor=SURFACE)
    plt.close(fig)
    return path


def main() -> None:
    OUT.mkdir(exist_ok=True)
    cpih = load_cpih_april()
    cols = ["occupation", "real_cagr", "rel_cagr", "jobs_cagr", "quadrant", "nlw_flag"]
    cont = continuity_check(cpih)
    cont.to_csv(OUT / "continuity_check.csv")
    print(f"Continuity across SOC change: {int(cont['passes'].sum())} of {len(cont)} shared codes pass")
    print(cont["reason"].value_counts().to_string())
    for name, (y0, y1) in WINDOWS.items():
        codes = cont.index[cont["passes"]] if y0 < SOC_BREAK[1] <= y1 else None
        df = analyse_window(name, y0, y1, cpih, codes)
        df.to_csv(OUT / f"real_pay_{name}.csv")
        chart_ranking(df)
        chart_quadrants(df)

        print(f"\n=== {name}: {df.attrs['label']}  ({len(df)} occupations, "
              f"all-employee real growth {df.attrs['bench']:+.2f}%/yr) ===")
        print(df["quadrant"].value_counts().to_string())
        print("\nTop 10 vs market (excluding minimum-wage-flagged):")
        print(df[~df["nlw_flag"]].head(10)[cols].to_string())
        print("\nBottom 10 vs market:")
        print(df.tail(10)[cols].to_string())
    print(f"\nWrote CSVs and charts to {OUT}")


if __name__ == "__main__":
    main()
