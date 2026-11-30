"""Why real wages have barely grown: an accounting decomposition with ONS national accounts.

Real consumer pay per hour can be written exactly as a product of four things:

    wage / CPIH  =  output per hour                 (productivity: how much is produced)
                 x  labour share                    (how much of it goes to workers)
                 x  GDP deflator / CPIH             (price of what the UK makes vs what workers buy)
                 x  wages / total compensation      (cash pay vs employer pensions and NICs)

Taking logs, each period's real wage growth splits into these four contributions (plus a small
residual from chain-linking). If wages "are all eaten by inflation", it must show up in one of them:
either the economy produced little more per hour, or workers got a smaller cut, or the things
workers buy got dearer than the things the UK sells, or more of pay went to non-cash costs.

Then the measured pay series: AWE (mean weekly pay, all employees) and ASHE (median hourly pay),
which add the hours-per-worker and median-vs-mean (inequality) gaps.

Data: ONS time series in data/raw/macro/ (see data/SOURCES.md), CPIH L522, ASHE Table 14.
Outputs: output/wages_decomposition.csv, output/wages_index.csv, output/wages_inflation.png

    uv run python analysis/wages_inflation.py
"""

from __future__ import annotations

import math
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

import real_pay as rp

ROOT = Path(__file__).resolve().parent.parent
MACRO = ROOT / "data" / "raw" / "macro"
OUT = ROOT / "output"

FLOWS = {"dtwm": "comp", "ybha": "gdp_cp", "abmi": "gdp_cvm", "royj": "wages_hh", "royk": "employer_sc",
         "npel": "business_inv"}
LEVELS = {"ybus": "hours_m", "mgrn": "employees_k", "mgrz": "workers_k", "ybgb": "gdp_deflator"}
MONTHLY = {"kab9": "awe", "../cpih_l522": "cpih"}
PERIODS = [(1990, 2008), (2000, 2008), (2008, 2019), (2019, 2025), (2008, 2025), (2011, 2025)]
LAST = 2025  # last complete calendar year


def _series(cdid: str) -> pd.DataFrame:
    d = pd.read_csv(MACRO / f"{cdid}.csv", header=None, names=["period", "value"], skiprows=8)
    d["value"] = pd.to_numeric(d["value"], errors="coerce")
    return d.dropna()


def _quarterly(cdid: str, how: str) -> pd.Series:
    d = _series(cdid)
    q = d[d["period"].str.fullmatch(r"\d{4} Q[1-4]")].copy()
    q["year"] = q["period"].str[:4].astype(int)
    g = q.groupby("year")["value"]
    full = g.count() == 4
    return (g.sum() if how == "sum" else g.mean())[full]


def _monthly(cdid: str) -> pd.Series:
    d = _series(cdid)
    m = d[d["period"].str.fullmatch(r"\d{4} [A-Z]{3}")].copy()
    m["year"] = m["period"].str[:4].astype(int)
    g = m.groupby("year")["value"]
    return g.mean()[g.count() == 12]


def annual() -> pd.DataFrame:
    cols = {v: _quarterly(k, "sum") for k, v in FLOWS.items()}
    cols |= {v: _quarterly(k, "mean") for k, v in LEVELS.items()}
    cols |= {v: _monthly(k) for k, v in MONTHLY.items()}
    a = pd.DataFrame(cols).loc[:LAST]
    hours = a["hours_m"] * 1e6 * 52                       # hours worked per year, all workers
    selfemp_adj = a["workers_k"] / a["employees_k"]       # impute employee pay rate to the self-employed
    a["productivity"] = a["gdp_cvm"] * 1e6 / hours         # real GDP per hour
    a["labour_share"] = a["comp"] * selfemp_adj / a["gdp_cp"]
    a["price_wedge"] = a["gdp_deflator"] / a["cpih"]        # producer vs consumer prices
    a["cash_share"] = a["wages_hh"] / (a["wages_hh"] + a["employer_sc"])
    a["comp_per_hour"] = a["comp"] * 1e6 * selfemp_adj / hours
    a["wage_per_hour"] = a["comp_per_hour"] * a["cash_share"]
    a["real_wage_hour"] = a["wage_per_hour"] / a["cpih"]
    a["real_awe"] = a["awe"] / a["cpih"]
    a["bi_share"] = a["business_inv"] / a["gdp_cvm"]          # real business investment / real GDP
    a["hours_per_employee"] = a["hours_m"] * 1e6 / (a["workers_k"] * 1e3)
    return a


def ashe_all_employees() -> pd.Series:
    """ASHE all-employee median hourly pay excl. overtime (April), deflated by April CPIH."""
    cpih = rp.load_cpih_april()
    out = {}
    for y in range(2011, LAST + 1):
        _, allv = rp.load_year(y)
        out[y] = allv["median"] / cpih[y]
    return pd.Series(out)


def decompose(a: pd.DataFrame, ashe: pd.Series) -> pd.DataFrame:
    parts = ["productivity", "labour_share", "price_wedge", "cash_share"]
    rows = []
    for y0, y1 in PERIODS:
        n = y1 - y0
        g = lambda s: 100 * math.log(s[y1] / s[y0]) / n   # log points per year
        r = {"period": f"{y0}-{y1}"}
        r["nominal_wage_hour"] = g(a["wage_per_hour"])
        r["cpih"] = g(a["cpih"])
        r["real_wage_hour"] = g(a["real_wage_hour"])
        r |= {p: g(a[p]) for p in parts}
        r["residual"] = r["real_wage_hour"] - sum(r[p] for p in parts)
        r["real_awe_week"] = g(a["real_awe"]) if y0 >= 2000 else np.nan
        r["real_ashe_median_hour"] = g(ashe) if y0 >= 2011 else np.nan
        r["hours_per_worker"] = g(a["hours_per_employee"])
        r["business_investment"] = g(a["business_inv"])
        r["bi_share_of_gdp_avg"] = 100 * a["bi_share"].loc[y0:y1].mean()
        rows.append(r)
    return pd.DataFrame(rows).set_index("period")


def counterfactual(a: pd.DataFrame) -> dict[str, float]:
    """Productivity on its 1971-2007 trend: how much higher would output per hour be by 2025?"""
    p = np.log(a["productivity"])
    trend = (p[2007] - p[1971]) / 36
    gap = math.exp(p[2007] + trend * (LAST - 2007) - p[LAST]) - 1
    return {"trend_1971_2007": 100 * trend, "trend_2008_2025": 100 * (p[LAST] - p[2008]) / (LAST - 2008),
            "shortfall_2025": 100 * gap}


def chart(a: pd.DataFrame, ashe: pd.Series) -> Path:
    idx = lambda s: 100 * s / s[2008]
    s = a.loc[1998:]
    fig, ax = plt.subplots(figsize=(10, 6), facecolor=rp.SURFACE)
    rp._style(ax)
    ax.grid(axis="y", color=rp.GRID, linewidth=0.8)
    p = np.log(a["productivity"])
    tr = (p[2007] - p[1971]) / 36
    yrs = np.arange(2008, LAST + 1)
    ax.plot(yrs, 100 * np.exp(tr * (yrs - 2008)), color=rp.MUTED, linewidth=2, linestyle="--")
    ax.plot(s.index, idx(a["productivity"]).loc[1998:], color=rp.POS, linewidth=2)
    ax.plot(s.index, idx(a["real_wage_hour"]).loc[1998:], color=rp.INK, linewidth=2)
    ax.plot(s.index, idx(a["real_awe"]).loc[1998:], color=rp.NEG, linewidth=2)
    ash = 100 * ashe / ashe[2011] * idx(a["real_awe"])[2011] / 100
    ax.plot(ash.index, ash, color=rp.NEG, linewidth=2, linestyle=":")
    ax.axhline(100, color=rp.INK2, linewidth=0.8)
    end = lambda ser: (LAST + 0.3, ser[LAST])
    ax.annotate("pre-2008 productivity trend", (LAST + 0.3, 100 * math.exp(tr * (LAST - 2008))),
                fontsize=8, color=rp.INK2, va="center")
    ax.annotate("output per hour", end(idx(a["productivity"])), fontsize=8, color=rp.INK, va="center")
    ax.annotate("pay per hour (national accounts)", end(idx(a["real_wage_hour"])), fontsize=8, color=rp.INK,
                va="bottom")
    ax.annotate("weekly pay (AWE)", end(idx(a["real_awe"])), fontsize=8, color=rp.INK, va="top")
    ax.annotate("median hourly pay (ASHE)", end(ash), fontsize=8, color=rp.INK, va="center")
    ax.set_xlim(1998, LAST + 7.5)
    ax.set_xticks(range(2000, LAST + 1, 5))
    ax.spines["bottom"].set_bounds(1998, LAST)
    ax.set_ylabel("Index, 2008 = 100 (real, CPIH-deflated)", color=rp.INK2, fontsize=9)
    fig.suptitle("Pay followed output per hour, and output per hour stopped growing in 2008",
                 x=0.02, ha="left", color=rp.INK, fontsize=13, fontweight="bold")
    fig.text(0.02, 0.925, "UK, calendar-year averages. Output per hour = real GDP / total hours worked. "
             "Pay per hour = compensation excl. employer contributions,\nself-employed imputed at the employee rate. "
             "ASHE median rebased to AWE in 2011. Source: ONS.", ha="left", va="top", color=rp.INK2, fontsize=8)
    fig.tight_layout(rect=(0, 0, 1, 0.9))
    path = OUT / "wages_inflation.png"
    fig.savefig(path, dpi=150, facecolor=rp.SURFACE)
    plt.close(fig)
    return path


def main() -> None:
    a = annual()
    ashe = ashe_all_employees()
    d = decompose(a, ashe)
    cf = counterfactual(a)
    d.round(2).to_csv(OUT / "wages_decomposition.csv")
    keep = ["productivity", "labour_share", "price_wedge", "cash_share", "cpih", "awe", "real_awe",
            "real_wage_hour", "hours_per_employee", "bi_share"]
    a[keep].loc[1971:].join(ashe.rename("real_ashe_median")).round(5).to_csv(OUT / "wages_index.csv")
    chart(a, ashe)
    pd.set_option("display.width", 220)
    print("Log points per year:")
    print(d.round(2).T.to_string())
    print(f"\nOutput per hour: {cf['trend_1971_2007']:.2f}%/yr 1971-2007, {cf['trend_2008_2025']:.2f}%/yr 2008-25; "
          f"{LAST} level is {cf['shortfall_2025']:.0f}% below the old trend")
    print("\nReal AWE and CPIH, % change on year:")
    print((100 * a[["awe", "cpih", "real_awe", "productivity"]].loc[2018:].pct_change()).round(1).dropna().T.to_string())
    for y in (1990, 2000, 2008, 2011, 2019, 2021, 2023, LAST):
        print(y, {k: round(a.loc[y, k], 3) for k in ("labour_share", "price_wedge", "cash_share")})


if __name__ == "__main__":
    main()
