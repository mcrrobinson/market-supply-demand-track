"""Sponsored work visa grants by 4-digit occupation (Home Office immigration system statistics).

Revealed demand: an employer sponsoring a worker from abroad pays a sponsor licence, a
Certificate of Sponsorship fee and the Immigration Skills Charge (~£1,000 per worker per year).
That is costly evidence that hiring domestically at the going wage failed.

Two snapshots, because the Home Office only publishes reliable 4-digit codes in two frames:
    soc2010  2021-2023 average   'Sponsored work visas by occupation' SOC 2010 file (Q1 2021 - Q1 2024)
    soc2020  2025                SOC 2020 file; 4-digit codes only from Q4 2024 (earlier quarters
                                 are modelled SOC 2010 -> 2020 conversions, published without unit group)

Counts are entry clearance grants to main applicants outside the UK, matched to a Certificate of
Sponsorship. In-country switches (large for care workers) are NOT included.

Routes: grants_pa counts only the labour-market routes, Skilled Worker and Health and Care Worker
(what the MAC treats as shortage evidence). Seasonal Worker grants are kept separately
(seasonal_pa): they are short placements under a government-set quota, so they show demand but no
price signal. Religious, charity, creative, sport, exchange and intra-company routes are excluded.

Rule changes dominate the time comparison (care worker route opened Feb 2022 and closed to new
overseas recruitment July 2025; dependant ban March 2024; salary and skill thresholds raised April
2024 and July 2025), so treat each snapshot as a cross-section, not as a trend.
"""

from __future__ import annotations

from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "raw"
CACHE = ROOT / "data" / "processed" / "visa_grants_by_soc.csv"

SOC2010_YEARS = (2021, 2022, 2023)
SOC2020_YEAR = 2025
SKILLED_ROUTES = ("Skilled Worker", "Health and Care Worker")
SEASONAL = "Seasonal Worker"


def _soc2010() -> pd.DataFrame:
    d = pd.read_excel(RAW / "visas_soc2010.xlsx", sheet_name="Data_Occ_D02", header=1)
    d = d[d["Year"].isin(SOC2010_YEARS)]
    d["code"] = pd.to_numeric(d["SOC code"], errors="coerce").astype("Int64").astype(str)
    return d.assign(frame="soc2010", years=len(SOC2010_YEARS))


def _soc2020() -> pd.DataFrame:
    d = pd.read_excel(RAW / "visas_soc2020.xlsx", sheet_name="Data_Occ_D02", header=3)
    d = d[d["Year"] == SOC2020_YEAR]
    d["code"] = d["Occ. unit group"].astype(str).str.extract(r"^(\d{4})")[0]
    return d.assign(frame="soc2020", years=1)


def build() -> pd.DataFrame:
    """Annual grants per 4-digit code and frame: skilled routes (grants_pa) and seasonal (seasonal_pa)."""
    rows = []
    for d in (_soc2010(), _soc2020()):
        d = d[d["code"].str.fullmatch(r"\d{4}", na=False)]
        route = d["Visa type subgroup"].astype(str).str.strip()
        d = d.assign(skilled=route.isin(SKILLED_ROUTES) * d["Grants"],
                     seasonal=route.str.startswith(SEASONAL) * d["Grants"])
        g = d.groupby(["frame", "code"]).agg(skilled=("skilled", "sum"), seasonal=("seasonal", "sum"),
                                             years=("years", "first")).reset_index()
        g["grants_pa"] = g["skilled"] / g["years"]
        g["seasonal_pa"] = g["seasonal"] / g["years"]
        rows.append(g[["frame", "code", "grants_pa", "seasonal_pa"]])
    return pd.concat(rows, ignore_index=True)


def load() -> pd.DataFrame:
    """Cached build(); delete data/processed/visa_grants_by_soc.csv to rebuild from the raw files."""
    if not CACHE.exists():
        CACHE.parent.mkdir(parents=True, exist_ok=True)
        build().to_csv(CACHE, index=False)
    return pd.read_csv(CACHE, dtype={"code": str})


if __name__ == "__main__":
    v = load()
    print(v.groupby("frame")["grants_pa"].agg(["count", "sum"]))
    for f in ("soc2010", "soc2020"):
        print(f"\nTop occupations by annual grants, {f}:")
        print(v[v["frame"] == f].nlargest(10, "grants_pa").to_string(index=False))
