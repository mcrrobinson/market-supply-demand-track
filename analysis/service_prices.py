"""What customers pay for labour-intensive services vs what employees in the same trade earn.

Source: ONS CPI price quotes (the individual prices ONS collectors record each month), April
each year to match ASHE. The basket includes hourly rates for several trades, so we can compare the
customer's price per hour with the employee's pay per hour, which is the self-employed blind spot
in ASHE (most barbers, many plumbers and electricians work for themselves).

For each service item and window we compute:
    price_cagr          nominal growth of the mean quoted price (% per year)
    vs_earnings         price_cagr minus all-employee nominal median pay growth (pp/yr). Labour-
                        intensive services inflate faster than CPI with no scarcity at all (Baumol),
                        so the fair benchmark is earnings, not prices.
    wage_cagr           nominal growth of the ASHE employee median for the matched occupation
    vs_own_wage         price_cagr minus wage_cagr: customer prices outrunning employee pay means
                        the gain went to firms / the self-employed (or to costs), not to employees
    rate_to_wage_*      hourly items only: customer hourly rate / employee median hourly pay

Plus a price x throughput band for barbers and hairdressers (see barber_band()).

Caveats: quotes are collector-recorded list prices, often rounded and sticky (plumber £50/hr for
years); the childminder rate is per child; the decorator rate is per day; April 2021 has no haircut
or driving-lesson quotes (lockdown); the only 2019 file is August; 2015-16 are not used.

Run:  uv run python analysis/service_prices.py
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
RAW = ROOT / "data" / "raw" / "cpi_quotes"
OUT = ROOT / "output"

# April price-quote file per year (ONS item indices and price quotes dataset; see data/SOURCES.md).
QUOTE_FILES = {
    2011: ("2011-pricequote2011/price_quote_2011_q2.csv", 201104),
    2012: ("2012-pricequote2012/price_quote_2012_q2.csv", 201204),
    2018: ("2018-pricequote201804/price_quote_201804.csv", None),
    2019: ("2019-upload-pricequotes201908.csv", None),  # August: no April 2019 file published
    2021: ("2021-upload-pricequotes202104.csv", None),
    2022: ("2022-upload-pricequotes202204.csv", None),
    2024: ("2024-upload-pricequotes202404.csv", None),
    2025: ("2025-pricequotes202504.xlsx", None),
}
WINDOWS = {"long": (2011, 2025), "soc2010": (2011, 2019), "soc2020": (2021, 2025)}

# CPI item -> occupation. Codes are given for both frames because SOC 2020 renumbered several
# (5315 is carpenters in SOC 2010 but plumbers in SOC 2020). unit: hour | day | job.
ITEMS = [
    (410508, "Plumber, hourly rate", "hour", "5314", "5315"),
    (410509, "Electrician, hourly rate", "hour", "5241", "5241"),
    (410518, "Carpenter, hourly rate", "hour", "5315", "5316"),
    (410517, "Decorator, daily rate", "day", "5323", "5323"),
    (440101, "Domestic cleaner, hourly rate", "hour", "9233", "9223"),
    (440120, "Childminder, hourly rate (per child)", "hour", "6122", "6114"),
    (440254, "Solicitor, hourly rate", "hour", "2413", "2412"),
    (440105, "Driving lesson, 1 hour", "hour", "8215", "8215"),
    (520301, "Men's haircut", "job", "6221", "6221"),
    (520303, "Women's cut and blow-dry", "job", "6221", "6221"),
    (520331, "Basic manicure", "job", "6222", "6222"),
    (610231, "Car service, local garage", "job", "5231", "5231"),
    (440104, "Dry cleaning, man's suit", "job", "9234", "9224"),
]
ITEM = pd.DataFrame(ITEMS, columns=["item_id", "service", "unit", "soc2010", "soc2020"]).set_index("item_id")

# Price x throughput assumptions for a self-employed barber / hairdresser renting a chair.
# None of these are published; they are ranges to vary, not estimates.
CUTS_PER_HOUR = {520301: (2.0, 3.0), 520303: (1.0, 1.5)}   # men's 20-30 min; women's 40-60 min
UTILISATION = (0.5, 0.65, 0.8)                             # share of open hours with a client in the chair
CHAIR_RENT_PER_HOUR = 4.0                                  # e.g. £160/week over 40 open hours

warnings.filterwarnings("ignore", message=".*xlrd engine is deprecated.*")


def load_quotes(year: int) -> pd.DataFrame:
    """Valid quotes (ONS validity 3 or 4) for the service items, one year."""
    name, date = QUOTE_FILES[year]
    path = RAW / name
    d = pd.read_excel(path) if path.suffix == ".xlsx" else pd.read_csv(path, low_memory=False)
    d.columns = [c.lower() for c in d.columns]
    if date:
        d = d[d["quote_date"] == date]
    # Validity is coded 3/4 (valid) up to 2024 and as a boolean from 2025.
    valid = d["validity"].astype(bool) if d["validity"].dtype == bool else d["validity"].isin([3, 4])
    d = d[valid & (d["price"] > 0) & d["item_id"].isin(ITEM.index)]
    return d[["item_id", "price", "region"]].assign(year=year)


def item_prices() -> pd.DataFrame:
    """Mean, median and count of quoted prices per item and year."""
    q = pd.concat(load_quotes(y) for y in QUOTE_FILES)
    return q.groupby(["item_id", "year"])["price"].agg(["mean", "median", "count"]).reset_index()


def _ashe_medians() -> dict[int, tuple[pd.Series, float]]:
    out = {}
    for y in QUOTE_FILES:
        d, a = rp.load_year(y)
        out[y] = (d["median"], a["median"])
    return out


def _avg(values: list[float]) -> float:
    vals = [v for v in values if pd.notna(v)]
    return sum(vals) / len(vals) if vals else float("nan")


def analyse(prices: pd.DataFrame, ashe: dict, continuous: set[str]) -> pd.DataFrame:
    p = prices.set_index(["item_id", "year"])["mean"]
    rows = []
    for name, (y0, y1) in WINDOWS.items():
        ends = {"start": (y0, y0 + 1), "end": (y1 - 1, y1)}
        n = (sum(ends["end"]) - sum(ends["start"])) / 2
        all_s = _avg([ashe[y][1] for y in ends["start"]])
        all_e = _avg([ashe[y][1] for y in ends["end"]])
        earn = rp.cagr(all_s, all_e, n)
        for item, meta in ITEM.iterrows():
            # Endpoints average the available years (April 2021 lacks some lockdown-closed services).
            ps = _avg([p.get((item, y)) for y in ends["start"]])
            pe = _avg([p.get((item, y)) for y in ends["end"]])
            code = lambda y: meta["soc2010"] if y < rp.SOC_BREAK[1] else meta["soc2020"]
            ws = _avg([ashe[y][0].get(code(y)) for y in ends["start"]])
            we = _avg([ashe[y][0].get(code(y)) for y in ends["end"]])
            cross = code(y0) != code(y1) or (y0 < rp.SOC_BREAK[1] <= y1 and code(y1) not in continuous)
            price_cagr = rp.cagr(ps, pe, n)
            wage_cagr = rp.cagr(ws, we, n)
            row = dict(window=name, item_id=item, service=meta["service"], unit=meta["unit"],
                       soc=f"{code(y0)}→{code(y1)}" if code(y0) != code(y1) else code(y1),
                       price_start=ps, price_end=pe, price_cagr=price_cagr,
                       vs_earnings=price_cagr - earn, wage_start=ws, wage_end=we, wage_cagr=wage_cagr,
                       vs_own_wage=price_cagr - wage_cagr, earnings_cagr=earn,
                       wage_link="cross-frame (definition may differ)" if cross else "same occupation")
            if meta["unit"] == "hour":
                row["rate_to_wage_start"] = ps / ws
                row["rate_to_wage_end"] = pe / we
            rows.append(row)
    return pd.DataFrame(rows).round(2)


def barber_band(prices: pd.DataFrame, ashe: dict, year: int = 2025) -> pd.DataFrame:
    """Self-employed hourly takings band: price x cuts/hour x utilisation - chair rent, vs ASHE employees."""
    p = prices.set_index(["item_id", "year"])["mean"]
    employee = ashe[year][0].get("6221")
    rows = []
    for item, (lo, hi) in CUTS_PER_HOUR.items():
        price = p.get((item, year))
        for u in UTILISATION:
            for cuts in (lo, hi):
                takings = price * cuts * u
                rows.append(dict(service=ITEM.loc[item, "service"], year=year, price=round(price, 2),
                                 cuts_per_hour=cuts, utilisation=u, takings_per_hour=round(takings, 2),
                                 net_of_chair_rent=round(takings - CHAIR_RENT_PER_HOUR, 2),
                                 employee_median=employee,
                                 ratio_to_employee=round((takings - CHAIR_RENT_PER_HOUR) / employee, 1)))
    return pd.DataFrame(rows)


def chart(res: pd.DataFrame, window: str = "long") -> Path:
    """Dumbbell: customer price growth vs employee pay growth in the same trade, per service."""
    d = res[res["window"] == window].dropna(subset=["price_cagr"]).sort_values("price_cagr")
    earn = d["earnings_cagr"].iloc[0]
    fig, ax = plt.subplots(figsize=(10, 6.5), facecolor=rp.SURFACE)
    rp._style(ax)
    y = range(len(d))
    for i, (_, r) in enumerate(d.iterrows()):
        if pd.notna(r["wage_cagr"]):
            ax.plot([r["wage_cagr"], r["price_cagr"]], [i, i], color=rp.GRID, linewidth=2, zorder=1)
    ax.scatter(d["wage_cagr"], y, s=46, color=rp.MUTED, zorder=2, label="Employee median pay in the trade (ASHE)",
               edgecolor=rp.SURFACE, linewidth=1)
    ax.scatter(d["price_cagr"], y, s=46, color=rp.POS, zorder=3, label="Price customers pay (CPI quotes)",
               edgecolor=rp.SURFACE, linewidth=1)
    ax.axvline(earn, color=rp.NEG, linewidth=1, linestyle="--")
    ax.text(earn, len(d) - 0.4, f" all-employee pay {earn:.1f}%/yr", color=rp.INK2, fontsize=8, va="bottom")
    labels = [s + ("  ◦" if "cross" in w else "") for s, w in zip(d["service"], d["wage_link"])]
    ax.set_yticks(list(y), labels)
    ax.set_ylim(-0.7, len(d) + 0.3)
    ax.legend(loc="upper left", fontsize=8, frameon=False, labelcolor=rp.INK2)
    ax.set_xlabel("Nominal growth, % per year", color=rp.INK2, fontsize=9)
    label = {"long": "2011–12 to 2024–25", "soc2010": "2011–12 to 2018–19", "soc2020": "2021–22 to 2024–25"}[window]
    fig.suptitle(f"What customers pay vs what employees earn, {label}", x=0.02, ha="left",
                 color=rp.INK, fontsize=13, fontweight="bold")
    fig.text(0.02, 0.935, "Mean ONS CPI price quote (April) vs ASHE median hourly pay for the matched occupation. "
             "Prices left of the dashed line\nfell relative to UK earnings. ◦ = occupation code changed in 2021, so "
             "the wage comparison spans two definitions.\nSource: ONS consumer price quotes; ONS ASHE Table 14.6a.",
             ha="left", va="top", color=rp.INK2, fontsize=8)
    fig.tight_layout(rect=(0, 0, 1, 0.88))
    path = OUT / f"service_prices_{window}.png"
    fig.savefig(path, dpi=150, facecolor=rp.SURFACE)
    plt.close(fig)
    return path


def main() -> None:
    OUT.mkdir(exist_ok=True)
    prices = item_prices()
    ashe = _ashe_medians()
    cont = pd.read_csv(OUT / "continuity_check.csv", dtype={"code": str})
    continuous = set(cont.loc[cont["passes"], "code"])
    res = analyse(prices, ashe, continuous)
    res.to_csv(OUT / "service_prices.csv", index=False)
    band = barber_band(prices, ashe)
    band.to_csv(OUT / "barber_band.csv", index=False)
    for w in WINDOWS:
        chart(res, w)

    pd.set_option("display.width", 220)
    cols = ["service", "soc", "price_start", "price_end", "price_cagr", "vs_earnings", "wage_cagr",
            "vs_own_wage", "rate_to_wage_start", "rate_to_wage_end", "wage_link"]
    for w in WINDOWS:
        print(f"\n=== {w} ===")
        print(res[res["window"] == w].sort_values("vs_earnings", ascending=False)[cols].to_string(index=False))
    print("\n=== Barber / hairdresser price x throughput band, 2025 ===")
    print(band.to_string(index=False))


if __name__ == "__main__":
    main()
