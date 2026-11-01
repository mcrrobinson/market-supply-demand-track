"""Public-sector panel: shortage evidence where pay is set by policy and can't reveal scarcity.

ASHE pay growth is a weak signal for nurses and teachers: national pay review bodies set their pay,
so a shortage shows up in quantities instead: recruits missing training targets, vacancies, people
leaving, and reliance on international recruitment. All of these are revealed (administrative
counts of what people did), not surveys.

Sources (see data/SOURCES.md):
    DfE Initial Teacher Training Census, table 2: postgraduate recruitment vs target by subject,
        2015/16 - 2025/26 (England)
    DfE School Workforce in England: teacher vacancy and temporarily-filled rates (2010/11 -
        2025/26) and FTE leaver rate (2010/11 - 2024/25), state-funded schools, England
    NMC register data tables, March 2026: register size, first-time joiners and leavers by UK vs
        international training, half-years from April 2020 (UK)

Outputs:
    output/public_sector_panel.csv   long table: series, year, value
    output/public_sector_flags.csv   nurse and teacher occupations: ASHE pay vs market, visa rate,
                                     quadrant, and the shortage evidence that relabels "oversupply"
                                     as pay-suppressed
    output/public_sector.png         four small multiples

Run after real_pay.py:  uv run python analysis/public_sector.py
"""

from __future__ import annotations

import warnings
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

import real_pay as rp

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "raw"
OUT = ROOT / "output"
ITT = RAW / "dfe" / "itt" / "data" / "table2_amended.csv"
SWF = RAW / "dfe" / "swf" / "data"
NMC = RAW / "nmc" / "nmc_register_mar2026_uk.xlsx"

ITT_SUBJECTS = ["Primary", "Secondary", "Mathematics", "Physics", "Chemistry", "Computing", "English"]

# Occupation codes per frame. SOC 2020 renumbered teachers (2314 = secondary in SOC 2010 but
# primary in SOC 2020) and split nurses into specialisms.
OCCUPATIONS = {
    "soc2010": {"2231": "nurses", "2232": "nurses", "2314": "secondary teachers", "2315": "primary teachers"},
    "soc2020": {"2231": "nurses", "2232": "nurses", "2233": "nurses", "2234": "nurses", "2235": "nurses",
                "2236": "nurses", "2237": "nurses", "2313": "secondary teachers", "2314": "primary teachers"},
}

warnings.filterwarnings("ignore", module="openpyxl")


def _ay(period: int) -> int:
    """DfE academic-year code 202425 -> 2025 (the calendar year the academic year ends)."""
    return int(str(period)[:4]) + 1


def itt_vs_target() -> pd.DataFrame:
    d = pd.read_csv(ITT, dtype=str)
    d = d[(d["breakdown_topic"] == "Target") & (d["inclusion_status"] == "Original")
          & d["itt_subject"].isin(ITT_SUBJECTS)]
    out = pd.DataFrame({"year": d["time_period"].astype(int).map(_ay), "subject": d["itt_subject"],
                        "target": pd.to_numeric(d["trainee_number"], errors="coerce"),
                        "pct_of_target": pd.to_numeric(d["trainee_percentage"], errors="coerce")})
    out["recruits"] = (out["target"] * out["pct_of_target"] / 100).round()
    return out


def teacher_vacancies() -> pd.DataFrame:
    d = pd.read_csv(SWF / "vacancies_number_rate_nat_reg_la_2010_2025.csv", dtype=str)
    d = d[(d["geographic_level"] == "National") & (d["establishment_type_group"] == "Total state-funded schools")
          & (d["post_grade"] == "Total")]
    return pd.DataFrame({"year": d["time_period"].astype(int).map(_ay),
                         "vacancy_rate": pd.to_numeric(d["rate"], errors="coerce"),
                         "temp_filled_rate": pd.to_numeric(d["temprate"], errors="coerce")})


def teacher_leavers() -> pd.DataFrame:
    cols = ["time_period", "establishment_type_group", "leaver_type", "grade", "sex", "age_group",
            "working_pattern", "ethnicity_major", "fte_leavers", "fte_leavers_percent"]
    d = pd.read_csv(SWF / "workforce_qual_leavers_2010_2024_national.csv", usecols=cols, dtype=str,
                    encoding="utf-8-sig")
    tot = (d["establishment_type_group"] == "Total state-funded schools")
    for c in ["leaver_type", "grade", "sex", "age_group", "working_pattern", "ethnicity_major"]:
        tot &= d[c] == "Total"
    d = d[tot]
    return pd.DataFrame({"year": d["time_period"].astype(int).map(_ay),
                         "leavers_fte": pd.to_numeric(d["fte_leavers"], errors="coerce"),
                         "leaver_rate": pd.to_numeric(d["fte_leavers_percent"], errors="coerce")})


def _nmc_rows(sheet: str, label_col: int, labels: dict[str, str]) -> pd.DataFrame:
    """Pick labelled rows from an NMC sheet whose header row holds the half-year periods."""
    raw = pd.read_excel(NMC, sheet_name=sheet, header=None)
    periods = raw.iloc[2]  # every sheet: row 2 holds the period headers; first block is counts
    out = {}
    for lab, name in labels.items():
        row = raw[raw.iloc[:, label_col].astype(str).str.strip() == lab].iloc[0]  # first = counts, UK
        out[name] = {periods[c]: row[c] for c in raw.columns[label_col + 1:] if pd.notna(periods[c])}
    return pd.DataFrame(out)


def nmc_flows() -> pd.DataFrame:
    """Financial-year (April-March) joiners, leavers and register size, UK-trained vs international."""
    j = _nmc_rows("Joiners", 1, {"Total": "joiners"})
    l = _nmc_rows("Leavers", 1, {"Total": "leavers"})
    ju = _nmc_rows("Training Country Joiners", 2, {"UK sub-total": "joiners_uk"})
    lu = _nmc_rows("Training Country Leavers", 2, {"sub-total": "leavers_uk"})
    reg = _nmc_rows("Registration Type", 1, {"Total": "register"})
    flows = pd.concat([j, l, ju, lu], axis=1)
    flows = flows[flows.index.astype(str).str.startswith("6 mths")].apply(pd.to_numeric, errors="coerce")
    end = pd.to_datetime(flows.index.str.extract(r"(\d{2}/\d{2}/\d{4})")[0].values, dayfirst=True)
    flows["fy"] = [d.year + (1 if d.month > 3 else 0) for d in end]  # FY ending March <fy>
    fy = flows.groupby("fy").sum(min_count=2)
    fy = fy[flows.groupby("fy").size() == 2]  # complete years only
    reg.index = pd.to_datetime(reg.index)
    march = reg[reg.index.month == 3]["register"].astype(float)
    fy["register_march"] = march.groupby(march.index.year).last()
    fy["intl_share_of_joiners"] = 1 - fy["joiners_uk"] / fy["joiners"]
    fy["leaver_rate"] = fy["leavers"] / fy["register_march"]
    fy["uk_trained_net"] = fy["joiners_uk"] - fy["leavers_uk"]
    return fy.reset_index().rename(columns={"fy": "year"})


def panel() -> pd.DataFrame:
    rows = []
    for _, r in itt_vs_target().iterrows():
        rows += [("itt_pct_of_target", r["subject"], r["year"], r["pct_of_target"]),
                 ("itt_recruits", r["subject"], r["year"], r["recruits"]),
                 ("itt_target", r["subject"], r["year"], r["target"])]
    for df, cols in ((teacher_vacancies(), ["vacancy_rate", "temp_filled_rate"]),
                     (teacher_leavers(), ["leaver_rate", "leavers_fte"])):
        for _, r in df.iterrows():
            rows += [(f"teacher_{c}", "All state-funded", r["year"], r[c]) for c in cols]
    for _, r in nmc_flows().iterrows():
        rows += [(f"nmc_{c}", "NMC register", r["year"], r[c]) for c in
                 ["joiners", "joiners_uk", "leavers", "leavers_uk", "register_march",
                  "intl_share_of_joiners", "leaver_rate", "uk_trained_net"]]
    return pd.DataFrame(rows, columns=["series", "group", "year", "value"]).sort_values(["series", "group", "year"])


INTL_HIGH = 0.25  # internationally trained share of new NMC registrants treated as reliance on imports


def flags(p: pd.DataFrame) -> pd.DataFrame:
    """Nurse and teacher occupations from the ASHE windows, with the quantity evidence alongside.

    An occupation is relabelled "pay-suppressed" when its pay lags the market (headline_rel < 0)
    and a quantity test shows strain: ITT recruitment below target on average over the window, or
    for nurses visa intensity at the migration-substitute threshold (SOC 2010 window, before NMC
    flow data) or international recruits >= INTL_HIGH of new registrants (SOC 2020 window).
    """
    mean = lambda s, g, ys: p.loc[(p["series"] == s) & (p["group"] == g) & p["year"].isin(ys), "value"].mean()
    span = {"soc2010": (range(2016, 2020), "2015/16-2018/19"), "soc2020": (range(2022, 2026), "2021/22-2024/25")}
    rows = []
    for w in ("soc2010", "soc2020"):
        years, label = span[w]
        d = pd.read_csv(OUT / f"real_pay_{w}.csv", dtype={"code": str}).set_index("code")
        rate = [c for c in d.columns if c.startswith("visa_rate")][0]
        for code, group in OCCUPATIONS[w].items():
            if code not in d.index:
                continue
            r = d.loc[code]
            if group == "nurses" and w == "soc2010":
                strain = r[rate] >= rp.VISA_HIGH
                evidence = f"{r[rate]:.1f} skilled visas per 1,000 jobs (2021-23)"
            elif group == "nurses":
                share = mean("nmc_intl_share_of_joiners", "NMC register", years)
                strain = share >= INTL_HIGH
                evidence = f"internationally trained {share:.0%} of new NMC registrants FY{label}"
            else:
                subject = "Secondary" if group == "secondary teachers" else "Primary"
                pct = mean("itt_pct_of_target", subject, years)
                strain = pct < 100
                evidence = f"{subject} ITT averaged {pct:.0f}% of target {label}"
                if subject == "Secondary" and w == "soc2020":
                    evidence += f"; physics {mean('itt_pct_of_target', 'Physics', years):.0f}%"
            rows.append(dict(window=w, code=code, occupation=r["occupation"], group=group,
                             pay_vs_market=r["headline_rel"], hours_vs_market=r["hours_rel_cagr"],
                             visa_rate=r[rate], quadrant=r["quadrant"], strain=bool(strain), evidence=evidence,
                             label="pay-suppressed" if (r["headline_rel"] < 0 and strain) else r["quadrant"]))
    return pd.DataFrame(rows).round(2)


def chart(p: pd.DataFrame) -> Path:
    s = lambda series, group: p[(p["series"] == series) & (p["group"] == group)].sort_values("year")
    fig, axes = plt.subplots(2, 2, figsize=(11, 7.5), facecolor=rp.SURFACE)
    for ax in axes.flat:
        rp._style(ax)
        ax.grid(axis="y", color=rp.GRID, linewidth=0.8)
        ax.grid(axis="x", visible=False)
        ax.spines["left"].set_visible(False)

    ax = axes[0, 0]
    for g, color in (("Primary", rp.MUTED), ("Secondary", rp.POS), ("Physics", rp.NEG)):
        d = s("itt_pct_of_target", g)
        ax.plot(d["year"], d["value"], color=color, linewidth=2, marker="o", markersize=3)
        ax.annotate(g, (d["year"].iloc[-1], d["value"].iloc[-1]), xytext=(5, 0), textcoords="offset points",
                    fontsize=8, color=rp.INK2, va="center")
    ax.axhline(100, color=rp.INK2, linewidth=1, linestyle="--")
    ax.margins(x=0.12)
    ax.set_title("Teacher training recruitment, % of DfE target", loc="left", fontsize=10, color=rp.INK)
    ax.text(0.0, -0.16, "2025/26 jump is mostly targets being cut (physics target halved)", transform=ax.transAxes,
            fontsize=7, color=rp.INK2)

    ax = axes[0, 1]
    v = s("teacher_vacancy_rate", "All state-funded")
    t = s("teacher_temp_filled_rate", "All state-funded")
    ax.plot(v["year"], v["value"], color=rp.POS, linewidth=2, marker="o", markersize=3)
    ax.plot(t["year"], t["value"], color=rp.MUTED, linewidth=2, marker="o", markersize=3)
    ax.annotate("Vacant", (v["year"].iloc[-1], v["value"].iloc[-1]), xytext=(5, 0), textcoords="offset points",
                fontsize=8, color=rp.INK2, va="center")
    ax.annotate("Temporarily filled", (t["year"].iloc[-1], t["value"].iloc[-1]), xytext=(5, 0),
                textcoords="offset points", fontsize=8, color=rp.INK2, va="center")
    ax.set_title("Teacher posts vacant or temporarily filled, % of teachers", loc="left", fontsize=10, color=rp.INK)

    ax = axes[1, 0]
    d = s("teacher_leaver_rate", "All state-funded")
    ax.plot(d["year"], d["value"], color=rp.POS, linewidth=2, marker="o", markersize=3)
    ax.set_title("Teachers leaving state schools, % of FTE per year", loc="left", fontsize=10, color=rp.INK)

    ax = axes[1, 1]
    d = s("nmc_intl_share_of_joiners", "NMC register")
    ax.bar(d["year"], d["value"] * 100, color=rp.POS, width=0.7, edgecolor=rp.SURFACE, linewidth=2)
    for x, y in zip(d["year"], d["value"] * 100):
        ax.text(x, y + 1, f"{y:.0f}%", ha="center", fontsize=8, color=rp.INK2)
    ax.set_title("Internationally trained, % of new NMC registrants", loc="left", fontsize=10, color=rp.INK)
    ax.set_xticks(d["year"], [f"{int(y) - 1}/{str(int(y))[2:]}" for y in d["year"]])

    for ax, series in zip(axes.flat[:3], ("itt_pct_of_target", "teacher_vacancy_rate", "teacher_leaver_rate")):
        ys = sorted(p.loc[p["series"] == series, "year"].astype(int).unique())
        ticks = ys[::2] if ys[-1] in ys[::2] else ys[1::2]
        ax.set_xticks(ticks, [f"{y - 1}/{str(y)[2:]}" for y in ticks])
        ax.set_xlim(ys[0] - 0.5, ys[-1] + 0.5)
    fig.suptitle("Where pay is set by policy, shortage shows up in quantities", x=0.02, ha="left",
                 color=rp.INK, fontsize=13, fontweight="bold")
    fig.text(0.02, 0.935, "Academic / financial years. Sources: DfE Initial Teacher Training Census; DfE School "
             "Workforce in England (state-funded schools, England); NMC register data tables (UK).",
             ha="left", va="top", color=rp.INK2, fontsize=8)
    fig.tight_layout(rect=(0, 0, 1, 0.92), h_pad=2.5)
    path = OUT / "public_sector.png"
    fig.savefig(path, dpi=150, facecolor=rp.SURFACE)
    plt.close(fig)
    return path


def main() -> None:
    p = panel()
    p.to_csv(OUT / "public_sector_panel.csv", index=False)
    f = flags(p)
    f.to_csv(OUT / "public_sector_flags.csv", index=False)
    chart(p)
    pd.set_option("display.width", 240)
    pd.set_option("display.max_colwidth", 90)
    wide = p[p["series"].isin(["itt_pct_of_target"])].pivot_table(index="year", columns="group", values="value")
    print("ITT recruitment, % of target:\n", wide.to_string())
    print("\nTeachers:\n", p[p["series"].isin(["teacher_vacancy_rate", "teacher_temp_filled_rate", "teacher_leaver_rate"])]
          .pivot_table(index="year", columns="series", values="value").to_string())
    print("\nNMC (financial year ending March):\n", nmc_flows().round(3).to_string(index=False))
    print("\nFlags:\n", f.to_string(index=False))


if __name__ == "__main__":
    main()
