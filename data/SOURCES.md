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
