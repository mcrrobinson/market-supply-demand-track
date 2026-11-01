# Data sources

Raw files live in `data/raw/` (gitignored). To rebuild:

## ASHE Table 14: earnings by 4-digit occupation
ONS dataset page (hosts every year, SOC 2010 up to 2020 and SOC 2020 from 2021):
https://www.ons.gov.uk/employmentandlabourmarket/peopleinwork/earningsandworkinghours/datasets/occupation4digitsoc2010ashetable14

We use the **revised** release for 2011–2025, unzipped to `data/raw/ashe14_<year>/`.
The script reads:
- `14.6a` Hourly pay, excluding overtime (median, number of jobs)
- `14.6b` Coefficient of variation (CV) for the above

## CPIH index (2015=100), series L522
https://www.ons.gov.uk/economy/inflationandpriceindices/timeseries/l522/mm23
Saved as `data/raw/cpih_l522.csv` via:
`curl -sL -o data/raw/cpih_l522.csv "https://www.ons.gov.uk/generator?format=csv&uri=/economy/inflationandpriceindices/timeseries/l522/mm23"`
April values are used to match ASHE's April reference date.

## Sponsored work visas by occupation (Home Office)
Immigration system statistics data tables, section "Sponsored work visas by occupation and industry":
https://www.gov.uk/government/statistical-data-sets/immigration-system-statistics-data-tables

- `data/raw/visas_soc2020.xlsx`: SOC 2020, Q1 2021 to Q2 2026 (sheet `Data_Occ_D02`, grants).
  4-digit unit groups are only published from Q4 2024; earlier quarters are modelled conversions.
  https://assets.publishing.service.gov.uk/media/6a85c4761b45e4e555421edd/occupation-soc2020-visas-datasets-jun-2026.xlsx
- `data/raw/visas_soc2010.xlsx`: SOC 2010, Q1 2021 to Q1 2024 (sheet `Data_Occ_D02`, column `SOC code`).
  https://assets.publishing.service.gov.uk/media/69959299b33a4db7ff889d4b/occupation-soc2010-visas-datasets-mar-2024.xlsx

`analysis/visas.py` aggregates these to `data/processed/visa_grants_by_soc.csv` (cache, gitignored).

## CPI price quotes (ONS)
"Consumer price inflation item indices and price quotes":
https://www.ons.gov.uk/economy/inflationandpriceindices/datasets/consumerpriceindicescpiandretailpricesindexrpiitemindicesandpricequotes

Saved in `data/raw/cpi_quotes/` (file names prefixed with the year). April files for 2018, 2021, 2022,
2024 and 2025; for 2011 and 2012 the yearly zips (Q2 file, filtered to April); for 2019 only the
August file is published. 2015 and 2016 are not used. Validity is coded 3/4 up to 2024 and boolean
from 2025. Service items used are listed in `ITEMS` in `analysis/service_prices.py`.
