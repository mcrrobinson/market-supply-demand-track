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

## Teacher supply (DfE, Explore Education Statistics)
Initial Teacher Training Census, "Download all data" (England):
https://explore-education-statistics.service.gov.uk/find-statistics/initial-teacher-training-census
Saved in `data/raw/dfe/itt/data/`. Uses `table2_amended.csv`: rows with `breakdown_topic` = Target,
`inclusion_status` = Original give the target (`trainee_number`) and % of target
(`trainee_percentage`) by subject, 2015/16 - 2025/26.

School Workforce in England, "Download all data":
https://explore-education-statistics.service.gov.uk/find-statistics/school-workforce-in-england
Saved in `data/raw/dfe/swf/data/` (school-level files deleted, ~950MB left). Uses
`vacancies_number_rate_nat_reg_la_2010_2025.csv` (national, total state-funded, all grades) and
`workforce_qual_leavers_2010_2024_national.csv` (all breakdowns = Total).

Scripted requests to the EES API returned 404s; the zip links were taken from each release's
download page in a browser.

## NMC register data tables (March 2026)
https://www.nmc.org.uk/globalassets/sitedocuments/data-reports/2026/nmc-register-march-2026-uk-data-tables.xlsx
Saved as `data/raw/nmc/nmc_register_mar2026_uk.xlsx` (needs a browser User-Agent to download).
Half-yearly from April 2020: register by type, first-time joiners and leavers, and joiners/leavers
by country of training (the UK sub-total row; international = total - UK). Summed to financial
years ending March.

## Census 2021 occupations (ONS)
"Occupations of those in employment by local area, working pattern, employment status and disability
status, England and Wales: Census 2021" (31 May 2023):
https://www.ons.gov.uk/employmentandlabourmarket/peopleinwork/employmentandemployeetypes/datasets/occupationsofthoseinemploymentbylocalareaworkingpatternemploymentstatusanddisabilitystatusenglandandwalescensus2021
Saved as `data/raw/census/occupations_status.xlsx`. Worksheet 1 gives 4-digit SOC 2020 by age band
(and region, sex, disability); worksheet 5 gives employees vs self-employed. Nomis tables RM102/RM103
and the ONS flexible-table API only go down to 3-digit minor groups, so they are not used.
(`occupations_age_sex.xlsx`, age by sex, was also downloaded but isn't needed.)

## Macro series for the wage decomposition (ONS)
Saved in `data/raw/macro/<cdid>.csv` via
`curl -sL -A "Mozilla/5.0" -o <cdid>.csv "https://www.ons.gov.uk/generator?format=csv&uri=/<topic path>/timeseries/<cdid>/<dataset>"`
(the topic path is the one on each series' ONS page; requests too close together get Cloudflare error 1015).

| CDID | Dataset | Series |
|---|---|---|
| KAB9 | LMS | AWE whole economy, total pay, £/week, SA |
| YBUS | LMS | Total actual weekly hours worked (millions) |
| MGRN / MGRZ | LMS | Employees / people in employment, 16+ (thousands) |
| ABMI | QNA | GDP, chained volume, £m |
| YBHA | QNA | GDP, current prices, £m |
| YBGB | QNA | GDP implied deflator |
| DTWM | UKEA | Compensation of employees, current prices, £m |
| ROYJ / ROYK | UKEA | Households' wages and salaries (D.11) / employers' social contributions (D.12), £m |
| NPEL | CXNV | Business investment, chained volume, £m |

The ONS productivity series LZVB (PRDY) did not download through the generator, so output per hour is
computed as ABMI / (YBUS × 52).
