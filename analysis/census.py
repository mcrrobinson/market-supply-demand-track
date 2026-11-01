"""Census 2021 overlay: who ASHE can't see, and who is about to retire.

Two revealed facts per 4-digit SOC 2020 occupation, from what 27 million people reported doing in
March 2021 (England and Wales, all workers aged 16+, employees and self-employed):

    self_employed_share   ASHE samples employees only, so where this is high the pay signal
                          describes a minority of the trade (barbers 59%, plumbers 51%).
    share_55plus          the retirement wave. Compared with under-30s it gives a crude
                          replacement ratio: young entrants per older worker who will leave
                          within ~10 years. Low pay growth plus an old workforce is a
                          shortage being stored up, not a surplus.

Source: ONS "Occupations of those in employment by local area, working pattern, employment status
and disability status, England and Wales: Census 2021" (31 May 2023), worksheets 1 (age) and
5 (employment status). See data/SOURCES.md.

Outputs:
    output/census_overlay.csv   SOC 2020 occupations: Census shares + ASHE pay (2021-25 window, and
                                the 2011-25 long window where the code is continuous) + flags
    output/census_age_pay.png   55+ share vs relative pay growth, self-employed-heavy trades marked

Run after real_pay.py:  uv run python analysis/census.py
"""

from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

import real_pay as rp

ROOT = Path(__file__).resolve().parent.parent
CENSUS = ROOT / "data" / "raw" / "census" / "occupations_status.xlsx"
OUT = ROOT / "output"

SELF_EMP_HIGH = 0.40   # ASHE sees fewer than 60% of workers: pay signal is a partial view
AGEING_X = 1.25        # 55+ share at least 1.25x the all-worker share
MIN_WORKERS = 10_000   # Census workers; keeps percentages stable

OLD = ["Aged 55 to 59 years", "Aged 60 to 64 years", "Aged 65 years and over"]
YOUNG = ["Aged 16 to 19 years", "Aged 20 to 24 years", "Aged 25 to 29 years"]


def _sheet(name: str) -> pd.DataFrame:
    d = pd.read_excel(CENSUS, sheet_name=name, header=7)
    d.columns = ["code", "occupation", "subgroup", "n", "pct"]
    d["code"] = d["code"].astype(str).str.strip()
    d["n"] = pd.to_numeric(d["n"], errors="coerce")
    return d[d["code"].str.fullmatch(r"\d{4}")]


def census_shares() -> pd.DataFrame:
    age = _sheet("1").pivot_table(index="code", columns="subgroup", values="n", aggfunc="sum")
    status = _sheet("5").pivot_table(index="code", columns="subgroup", values="n", aggfunc="sum")
    names = _sheet("5").drop_duplicates("code").set_index("code")["occupation"]
    out = pd.DataFrame({"occupation_census": names, "workers": age["Total population"]})
    out["self_employed_share"] = status["Self-employed"] / (status["Self-employed"] + status["Employees"])
    out["share_55plus"] = age[OLD].sum(axis=1) / out["workers"]
    out["share_under30"] = age[YOUNG].sum(axis=1) / out["workers"]
    out["young_per_old"] = age[YOUNG].sum(axis=1) / age[OLD].sum(axis=1)
    tot = age.sum()
    out.attrs["all_55plus"] = tot[OLD].sum() / tot["Total population"]
    out.attrs["all_young_per_old"] = tot[YOUNG].sum() / tot[OLD].sum()
    st = status.sum()
    out.attrs["all_self_employed"] = st["Self-employed"] / (st["Self-employed"] + st["Employees"])
    return out


def _spearman(a: pd.Series, b: pd.Series) -> float:
    ok = a.notna() & b.notna()
    return a[ok].rank().corr(b[ok].rank())


def overlay() -> pd.DataFrame:
    c = census_shares()
    pay = pd.read_csv(OUT / "real_pay_soc2020.csv", dtype={"code": str}).set_index("code")
    long = pd.read_csv(OUT / "real_pay_long.csv", dtype={"code": str}).set_index("code")
    d = c.join(pay[["occupation", "headline_rel", "pay_basis", "hours_rel_cagr", "quadrant"]], how="left")
    d = d.join(long[["headline_rel", "quadrant"]].add_suffix("_long"), how="left")
    d["ashe_partial"] = d["self_employed_share"] >= SELF_EMP_HIGH
    d["ageing"] = d["share_55plus"] >= AGEING_X * c.attrs["all_55plus"]
    # Retirement wave with no pay response: the shortage is ahead, not resolved by price yet.
    # Managers (major group 1) are old by career stage, not by a failing pipeline, so excluded.
    d["stored_shortage"] = d["ageing"] & (d["headline_rel"] <= 0) & ~d.index.str.startswith("1")
    # Where ASHE sees only part of a trade, CPI customer prices are the better pay signal.
    sp = pd.read_csv(OUT / "service_prices.csv")
    sp = sp[sp["window"] == "long"].assign(code=lambda x: x["soc"].astype(str).str.split("→").str[-1])
    sp = sp.groupby("code").agg(cpi_services=("service", "; ".join), cpi_price_vs_earnings_long=("vs_earnings", "mean"))
    d = d.join(sp, how="left")
    d.attrs.update(c.attrs)
    return d[d["workers"] >= MIN_WORKERS].reset_index()


LABELS = {"6221": "Hairdressers/barbers", "5315": "Plumbers", "5241": "Electricians", "5316": "Carpenters",
          "8211": "HGV drivers", "6114": "Childminders", "5111": "Farmers",
          "2134": "Programmers", "2313": "Secondary teachers", "2235": "Mental health nurses",
          "6135": "Care workers", "8215": "Driving instructors", "5323": "Decorators", "9223": "Cleaners"}


def chart(d: pd.DataFrame) -> Path:
    d = d[d["headline_rel"].notna()]
    fig, ax = plt.subplots(figsize=(10, 6.5), facecolor=rp.SURFACE)
    rp._style(ax)
    ax.grid(color=rp.GRID, linewidth=0.8)
    part = d["ashe_partial"]
    size = (d["workers"] / 3000).clip(8, 300)
    ax.scatter(d.loc[~part, "share_55plus"] * 100, d.loc[~part, "headline_rel"], s=size[~part],
               color=rp.MUTED, alpha=0.45, edgecolor=rp.SURFACE, linewidth=1)
    ax.scatter(d.loc[part, "share_55plus"] * 100, d.loc[part, "headline_rel"], s=size[part],
               color=rp.NEG, alpha=0.85, edgecolor=rp.SURFACE, linewidth=1)
    ax.axhline(0, color=rp.INK2, linewidth=1)
    ax.axvline(d.attrs["all_55plus"] * 100, color=rp.INK2, linewidth=1, linestyle="--")
    ax.text(d.attrs["all_55plus"] * 100 + 0.3, ax.get_ylim()[1], f"all workers {d.attrs['all_55plus']:.0%}",
            fontsize=8, color=rp.INK2, va="top")
    for _, r in d[d["code"].isin(LABELS)].iterrows():
        ax.annotate(LABELS[r["code"]], (r["share_55plus"] * 100, r["headline_rel"]),
                    xytext=(8, -12) if r["code"] == "6135" else (5, 3),
                    textcoords="offset points", fontsize=8, color=rp.INK)
    ax.scatter([], [], color=rp.NEG, s=40, label=f"≥{SELF_EMP_HIGH:.0%} self-employed (ASHE pay misses them)")
    ax.scatter([], [], color=rp.MUTED, s=40, label="mostly employees")
    ax.legend(loc="lower right", frameon=False, fontsize=8)
    ax.set_xlabel("Share of workers aged 55+, Census 2021 (%)", color=rp.INK2, fontsize=9)
    ax.set_ylabel("Real pay growth vs all employees, 2021–25 (pp/yr)", color=rp.INK2, fontsize=9)
    fig.suptitle("Older workforces show only a faint pay response", x=0.02, ha="left", color=rp.INK,
                 fontsize=13, fontweight="bold")
    fig.text(0.02, 0.925, "SOC 2020 occupations with ≥10k workers; dot size = Census workers. Pay: ASHE, employees only, "
             "policy-bound occupations excluded.\nCensus: England and Wales, March 2021. "
             "Taxi drivers, farmers and driving instructors have no ASHE pay estimate.",
             ha="left", va="top", color=rp.INK2, fontsize=8)
    fig.tight_layout(rect=(0, 0, 1, 0.9))
    path = OUT / "census_age_pay.png"
    fig.savefig(path, dpi=150, facecolor=rp.SURFACE)
    plt.close(fig)
    return path


def main() -> None:
    d = overlay()
    cols = ["code", "occupation_census", "workers", "self_employed_share", "share_55plus", "share_under30",
            "young_per_old", "headline_rel", "pay_basis", "hours_rel_cagr", "quadrant", "headline_rel_long",
            "quadrant_long", "cpi_services", "cpi_price_vs_earnings_long", "ashe_partial", "ageing", "stored_shortage"]
    d[cols].round(3).to_csv(OUT / "census_overlay.csv", index=False)
    chart(d)
    a = d.attrs
    print(f"All workers: 55+ {a['all_55plus']:.1%}, young per old {a['all_young_per_old']:.2f}, "
          f"self-employed {a['all_self_employed']:.1%}; {len(d)} occupations")
    print(f"Spearman, 55+ share vs pay 2021-25: {_spearman(d['share_55plus'], d['headline_rel']):.2f}; "
          f"vs pay 2011-25: {_spearman(d['share_55plus'], d['headline_rel_long']):.2f}")
    print(f"Spearman, self-employed share vs pay 2021-25: "
          f"{_spearman(d['self_employed_share'], d['headline_rel']):.2f}")
    pd.set_option("display.width", 240)
    show = ["code", "occupation_census", "workers", "self_employed_share", "share_55plus", "young_per_old",
            "headline_rel", "headline_rel_long", "quadrant", "cpi_price_vs_earnings_long"]
    print(f"\nASHE sees a partial view (≥{SELF_EMP_HIGH:.0%} self-employed), largest:")
    print(d[d["ashe_partial"]].nlargest(20, "workers")[show].round(2).to_string(index=False))
    print(f"\nStored shortage (55+ ≥ {AGEING_X}x average and pay not rising), largest:")
    print(d[d["stored_shortage"]].nlargest(20, "workers")[show].round(2).to_string(index=False))
    print("\nOldest workforces:")
    print(d.nlargest(12, "share_55plus")[show].round(2).to_string(index=False))


if __name__ == "__main__":
    main()
