# Niche skilled manual trades and plant jobs: why pay rose (or didn't)

Scope: crane drivers (8221), sheet metal workers (5213→5211), welding trades (5215→5213), vehicle body builders and repairers (5232), plasterers (5321), roofers (5313→5314), scaffolders (8141→8151), bricklayers (5312→5313), and tyre/exhaust/windscreen fitters (8135→8145). General building trades, construction professions and engineering technicians are covered in `construction.md` and `engineering.md`.

Pay measure throughout: ASHE Table 14.6a, **employee** median hourly pay excluding overtime, All employees. "rel" = occupation median ÷ all-employee median. "NLW×" = median ÷ adult minimum wage. Script and output: scratchpad `niche/trades/series.py` and `series.csv`.

## Summary: verdicts

| Occupation | Headline (pp/yr vs all) | Verdict | One-line reason |
|---|---|---|---|
| Crane drivers 8221 | +1.35 (2011–19); about +1 (2021–25, CV-filtered out of the scan) | **Modest real scarcity (best case in this group)** | rel rose 0.95→1.05 over 2011–19 while jobs fell and paid hours stayed about 50 a week. The workforce is the oldest in the group (Census young_per_old 0.41). The sample is small (5–8k jobs, CV 4–11%). |
| Vehicle body builders/repairers 5232 | +1.53 (2021–25); −0.09 long | **Rebound plus insurer price pass-through, not a durable rise** | Pay jumped in one year (2023, +13.5% vs all +8.2%), matching ABI's +15% labour-cost rise. But rel only went back from a 0.86–0.89 trough (2020–22) to its 2011–19 level (about 0.92–0.94). The 2025 headcount fell to 17k. |
| Welding trades 5215→5213 | −0.37 then +0.65 | **Rebound / floor-compressed; no broad scarcity** | rel was 0.94 in 2011 and 0.91 in 2025. The 2021–25 gain is recovery from the 2020–22 dip. p10 in 2025 (£12.49) sits just 2% above the NLW. Scarcity of coded welders is real but niche, and has been met by migration (Babcock hired about 300 Filipino welders). |
| Sheet metal workers 5213→5211 | +0.07 then +0.81 | **Artefact / rebound** | rel fell from about 0.95 (2011–19) to 0.80–0.83 (2020–21), then partly recovered to 0.88. The 2021–25 "gain" starts from the trough. Long-run relative pay fell. |
| Plasterers 5321 | +0.75, then −0.42; long −0.12 | **Composition (2011–19); unrepresentative sample** | The 2011–19 rise came with employee jobs falling from 10k to 7k (supply leaving the employee frame). Census: 83% self-employed, so ASHE sees about 1 in 9 plasterers. |
| Roofers 5313→5314 | −0.41 then +0.24 | **No scarcity** | rel was 0.93 in 2011 and 0.88 in 2025. Employee jobs rose. 71% self-employed. |
| Scaffolders 8141→8151 | −0.12 then −3.42 | **Easy entry plus demand fall; 2021–25 size exaggerated by the code change** | rel jumped 1.11→1.20 between 2019 and 2021 (the SOC switch), so the 2021–25 base is inflated. Even measured from 2018–19 (1.165) to 2024–25 (1.06) it is a real decline. Young workforce (young_per_old 2.2), no visa use. |
| Bricklayers 5312→5313 | −0.26 then −3.23 | **Not scarce in revealed pay; demand fell 2023–25; employees are an unrepresentative minority** | 78% self-employed (Census 63k workers vs about 10k ASHE employee jobs). Housebuilding slumped from 2023, and subcontractor prices fell. Bricklayers have the highest visa intensity in this group (12.3 per 1,000 jobs in 2021–23). |
| Tyre/exhaust/windscreen fitters 8135→8145 | +0.05 then +0.27 (p75 basis) | **Floor-driven** | NLW× stayed flat at about 1.13–1.15 in 2021–25 while the all-employee multiple fell 1.57→1.48. p25 in 2025 is 1.05× the NLW. |

Bottom line: none of these trades shows a strong, durable relative pay rise for employees. The two with the best claim to scarcity are crane drivers (a slow rise over 2011–19, ageing workforce, few entrants) and vehicle body repairers (a 2023 step funded by insurers). The construction-site trades widely labelled "shortages" (bricklayers, scaffolders, plasterers, roofers) show flat or falling relative employee pay.

## Data (repo / ASHE, revealed)

### All-employee benchmark
| | 2011 | 2015 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|---|---|---|---|
| All-employee median £/h | 11.07 | 11.72 | 13.22 | 13.68 | 14.06 | 14.74 | 15.95 | 17.04 | 17.90 |
| NLW× | 1.87 | 1.80 | 1.61 | 1.57 | 1.58 | 1.55 | 1.53 | 1.49 | 1.47 |

The NLW multiple falls for every group because the NLW rose faster than pay in general. The test is therefore **whether an occupation's NLW× fell less than the all-employee one**:
- 2-year endpoints for 2021–25: all-employee falls 1.565→1.48 (−5.4%).
- Fell less than that: vehicle body 1.385→1.365 (−1.4%), crane 1.51→1.475 (−2.3%), tyre 1.175→1.145 (−2.6%), sheet metal 1.325→1.285 (−3%), welding 1.39→1.335 (−4%).
- Fell more: roofers 1.37→1.30 (−5%), plasterers 1.49→1.385 (−7%), scaffolders 1.845→1.565 (−15%), bricklayers 1.565→1.345 (−14%).

Tyre fitters' near-constant NLW× at 1.13–1.15 is the floor-tracking signature: they are paid a fixed mark-up on the minimum wage.

### Year by year: rel (occupation median ÷ all-employee median), with jobs in thousands in brackets
| Year | Crane | Veh body | Welding | Sheet metal | Plasterers | Roofers | Scaffolders | Bricklayers | Tyre |
|---|---|---|---|---|---|---|---|---|---|
| 2011 | 0.94 (7) | 0.92 (22) | 0.94 (44) | 0.98 (13) | 0.96 (10) | 0.93 (12) | 1.21 (14) | 1.00 (19) | 0.70 (16) |
| 2013 | 0.97 (8) | 0.93 (19) | 0.95 (42) | 0.96 (10) | 0.95 (7) | 0.89 (13) | 1.18 (15) | 1.00 (17) | 0.67 (16) |
| 2015 | 1.05 (10) | 0.96 (23) | 0.94 (48) | 0.92 (12) | 0.94 (9) | 0.94 (13) | 1.13 (16) | 0.97 (20) | 0.71 (15) |
| 2017 | 1.05 (8) | 0.94 (21) | 0.91 (47) | 0.97 (10) | 0.95 (7) | 0.95 (16) | 1.22 (17) | 0.95 (18) | 0.68 (16) |
| 2018 | 1.07 (7) | 0.91 (21) | 0.93 (47) | 0.96 (11) | 0.99 (7) | 0.92 (16) | 1.22 (20) | 0.96 (19) | 0.70 (19) |
| 2019 | 1.02 (6) | 0.92 (23) | 0.91 (49) | 0.93 (10) | 1.01 (7) | 0.90 (14) | 1.11 (17) | 1.00 (16) | 0.73 (19) |
| 2020 | 1.02 (6) | 0.86 (20) | 0.86 (50) | 0.80 (10) | 0.94 (–) | 0.84 (14) | 1.01 (14) | 0.86 (18) | 0.69 (15) |
| **2021 (SOC 2020)** | 0.94 (6) | 0.89 (21) | 0.90 (42) | 0.83 (7) | 0.94 (7) | 0.85 (12) | **1.20** (14) | 1.00 (**10**) | 0.72 (18) |
| 2022 | 0.99 (5) | 0.88 (21) | 0.88 (40) | 0.86 (10) | 0.96 (6) | 0.89 (12) | 1.16 (14) | 1.00 (10) | 0.78 (14) |
| 2023 | 1.06 (6) | 0.92 (23) | 0.92 (42) | 0.85 (10) | 0.97 (6) | 0.94 (13) | 1.00 (10) | 0.91 (8) | 0.71 (11) |
| 2024 | 1.00 (7) | 0.93 (21) | 0.90 (39) | 0.86 (10) | 0.97 (7) | 0.88 (13) | 1.05 (12) | 0.90 (9) | 0.76 (13) |
| 2025 | 1.00 (8) | 0.92 (17) | 0.91 (41) | 0.88 (8) | 0.91 (7) | 0.88 (13) | 1.07 (14) | 0.92 (10) | 0.78 (15) |

### Medians (£/h) and dispersion, selected years
| | 2011 | 2019 | 2021 | 2023 | 2025 | 2025 p25 | 2025 p75 | mean paid hrs/wk 2025 |
|---|---|---|---|---|---|---|---|---|
| Crane | 10.45 | 13.55 | 13.21 | 16.91 | 17.83 | 16.04 | x | 48.8 (about 50 all years) |
| Veh body | 10.20 | 12.22 | 12.50 | 14.73 | 16.51 | 14.99 | 18.91 | 40.6 |
| Welding | 10.46 | 12.00 | 12.59 | 14.67 | 16.28 | 14.33 | 18.64 | 41.6 |
| Sheet metal | 10.90 | 12.29 | 11.69 | 13.49 | 15.70 | 13.99 | 17.98 | 40.2 |
| Plasterers | 10.58 | 13.39 | 13.15 | 15.46 | 16.26 | 14.44 | x | 37.8 |
| Roofers | 10.31 | 11.86 | 12.00 | 14.92 | 15.73 | 13.08 | 17.51 | 39.0 |
| Scaffolders | 13.38 | 14.68 | 16.81 | 16.00 | 19.21 | 16.05 | 24.22 | 42.1 |
| Bricklayers | 11.03 | 13.23 | 14.12 | 14.50 | 16.46 | 12.96 | 18.63 | 38.6 |
| Tyre | 7.79 | 9.59 | 10.10 | 11.39 | 14.00 | 12.88 | 15.62 | 42.8 |

Welding p10 in 2025 is £12.49 (NLW £12.21), so the bottom decile is pinned to the floor. The p90 is suppressed for all of these trades.

### Flags
- **2020** is depressed for almost every trade because of furlough distortions in ASHE hourly pay. Any 2020-based or 2021–22-based start point inflates 2021–25 growth for sheet metal, welding, vehicle body and roofers.
- **Code-change jumps (2020→2021):**
  - Scaffolders: rel 1.11 (2019) → 1.20 (2021), while 2020 was 1.01.
  - Bricklayers: the 5312 "bricklayers and masons" code had 18k jobs; the new 5313 "bricklayers" code has 10k jobs. This is a different population, as masons moved to 5312 "stonemasons".
  - Crane drivers: the code is unchanged, but rel fell 1.02→0.94.
  - Treat the scaffolder and bricklayer 2021–25 magnitudes (about −3.3 pp/yr) as overstated by a high 2021 start point.
- **Noise:**
  - Median CVs reach 11% for crane (2022), bricklayers (2023) and plasterers (2023).
  - Scaffolders in 2023 (10k jobs, CV 9.6) and bricklayers in 2023 (p25 £9.62) look like sample dips.
  - Crane drivers is a 5–8k-job cell.
- **Census 2021 (output/census_overlay.csv):**

  | Code | Occupation | Self-employed | Aged 55+ | young_per_old |
  |---|---|---|---|---|
  | 8221 | Crane drivers | 23% | 25% | **0.41** |
  | 5211 | Sheet metal workers | 10% | 35% | 0.50 |
  | 5213 | Welding trades | 14% | 25% | 0.90 |
  | 5232 | Vehicle body | 28% | 26% | 0.72 |
  | 5313 | Bricklayers | **78%** | 24% | 1.14 |
  | 5314 | Roofers | **71%** | 19% | 1.48 |
  | 5321 | Plasterers | **83%** | 17% | 1.28 |
  | 8151 | Scaffolders | 39% | 13% | 2.22 |
  | 8145 | Tyre fitters | 13% | 13% | 2.54 |

- **Visa intensity** (Skilled Worker grants per 1,000 jobs, output/real_pay_*.csv): bricklayers and masons 12.3 (2021–23); welding 5.1 (2021–23) → 7.7 (2025); sheet metal 4.4; vehicle body 4.3; roofers 3.6→2.5; scaffolders and tyre fitters 0.

## Causes by occupation

### Crane drivers: modest genuine scarcity
- **Repo data:** rel climbed from 0.94–0.97 (2011–13) to 1.05–1.07 (2014–18). This is the only steady pre-2020 relative rise in this group. Headcount fell (10k in 2014 to 6k in 2019–21), and long paid hours (about 50 a week) did not lengthen, so the pay rise was not bought with extra hours.
- **2021–25:** rel recovered 0.94→1.00 (2023: 1.06). NLW× fell less than all-employee. The workforce is ageing hard: young_per_old 0.41 is the second-lowest in the whole Census overlay.
- **Entry barriers:**
  - Operators need a CPCS (or NPORS) card plus an NVQ Level 2 for the "competent" blue card.
  - The CPCS scheme went through repeated disruption: CITB sold it to NOCN, renewal backlogs hit in 2019–20, and Unite called it "not fit for purpose" in 2020. Each episode raised the effective entry cost.
  - Sources: Construction Enquirer, Jan 2020: https://www.constructionenquirer.com/2020/01/29/industry-in-uproar-as-plant-skills-card-chaos-continues/ ; Scottish Construction Now: https://www.scottishconstructionnow.com/articles/construction-plant-competence-scheme-card-scheme-not-fit-for-purpose
- **Demand:**
  - London office development was strong through 2014–19 and stayed above the 10-year average into 2024. Deloitte's summer 2023 crane survey recorded a record number of refurbishment starts, but new starts fell 42% in winter 2024.
  - Source: https://www.deloitte.com/uk/en/about/press-room/winter-twenty-twenty-four-london-office-crane-survey.html
  - Caveat: the Deloitte survey counts office schemes, not cranes. I found no public, dated UK tower crane count (the RLB crane index is for other countries; no UK series found).
- **What specifically:** tower crane operators on London and major-city high-rise sites (very long hours, small specialist hire firms such as Bennetts and Select). ASHE 8221 also includes mobile and overhead/gantry crane drivers in plants and ports, and I cannot split these out.
- **Verdict:** a supply-constrained licensed niche. The 2011–19 rise looks real, but n is small and the 2021–25 path is mostly a recovery from the 2021 dip.

### Vehicle body builders and repairers: insurer-funded 2023 step, back to trend
- **Repo data:** rel was 0.92–0.96 in 2011–19, fell to 0.86–0.89 in 2020–22, and returned to 0.92–0.93 in 2023–25. The 2021–25 "+1.53 pp/yr" therefore restores the old relativity; the long-run figure is −0.09.
  - The step came in a single year: 2023, +13.5% nominal vs all +8.2%. 2024 was +7.5% vs +6.8%, and 2025 +4.3% vs +5.0%.
  - p10 rose to £13.88 in 2025, 1.14× the NLW, so pay is not pinned to the floor.
  - Headcount fell from 21–23k to 17k in 2025, likely partly sample noise (FT jobs 16k).
- **Revealed customer price (ABI):** these figures are reported by the insurer trade body from insurers' own payouts, so they are close to revealed.
  - Vehicle repair costs paid by insurers: £4.7bn (2022) → £6.1bn (2023, +31%) → £7.7bn (2024).
  - ABI reported repair **labour costs +15% and parts/materials +16% in 2023**.
  - Average comprehensive premium £543 (2023, +25%) → £622 (2024, +15%).
  - The 2023 employee pay step (+13.5%) lines up almost exactly with the +15% labour cost line.
  - ABI attributes the rise partly to a "shortage of skilled technicians" and "skills and capacity challenge in the vehicle repair sector" (stated).
  - In Q2 2026, average claims were £4,900 and claims paid £3.2bn (+7% y/y), with labour shortages and sensor/ADAS recalibration cited.
  - Sources: https://insurancebusinessmag.com/uk/news/breaking-news/2023-a-record-year-for-motor-payouts--abi-484163.aspx ; https://www.abi.org.uk/media-hub/news-post/motor-claims-hit-record-117-billion-in-2024 ; https://www.weightmans.com/media-centre/news/the-growing-cost-of-motor-claims-insights-from-abi-data/
- **Labour rate per hour:** I found no dated UK series of insurer-approved bodyshop labour rates.
  - What exists is What Car?'s survey of 279 independent garages (April 2023): UK average £76/h, ranging from £47 in Huddersfield to £141 in SW London. That is servicing labour, not insurer-agreed bodyshop rates. https://www.bodyshopmag.com/?p=42993
  - Historically, insurers held bodyshop rates down: a 2020 NBRA ask of +£4/h, and Northern Ireland insurers at about £24/h in 2012. That is a monopsony-like structure through insurer approved-repairer networks (DRPs).
  - The 2023 jump looks like that cap being lifted under post-COVID parts and labour inflation: bargaining power shifted to repairers as capacity tightened, rather than a pure skill shortage.
  - The repo's service_prices.csv only has "car service, local garage" (5231, long-run price ≈ wages), not body repair.
- **Technology:** ADAS sensors in bumpers and windscreens mean every repair needs calibration, and aluminium or EV structures need specialist repair.
  - The IMI estimated an 18,000-technician ADAS skills gap (stated; date unclear): https://bodyshopmag.com/?p=45139
  - Thatcham/IMI ADAS repair accreditation has existed since 2019: https://www.fleetnews.co.uk/news/latest-fleet-news/2019/10/25/thatcham-research-unveils-imi-accredited-adas-repair-course
  - This raises hours and parts per claim more than hourly pay.
- **Verdict:** 2023 was a genuine demand and price pass-through shock, but the level only returned to 2011–19 relativity. This is partial scarcity, not a structural rise. Watch 2026 ASHE: if rel stays at or above 0.93 with jobs at 17k, it is supply leaving.

### Welding trades: no broad scarcity; coded-welder niche handled by migration
- **Repo data:** rel was 0.94 in 2011, 0.86 in 2020 and 0.91 in 2025, so the long-run trend is down. 2021–25 (+0.65 pp/yr) is recovery from the 2020–22 dip. Jobs were flat at about 40k.
  - The pay spread is narrow (p25 £14.33, p75 £18.64) and p10 is at the NLW. p75 grew in line with the median, so there is no sign of a scarce upper tail at 4-digit level (p90 suppressed).
  - Visa intensity rose from 5.1 to 7.7 per 1,000 jobs: employers are using the migration route.
- **External:**
  - Babcock recruited about 300 Filipino welders for Rosyth naval shipbuilding (UK Defence Journal, 24 Oct 2025, citing The Times). Reasons given were real-terms FE college cuts and Scottish Enterprise refusing to fund a Clyde welding centre; the UK government will now fund it. https://ukdefencejournal.org.uk/babcock-turns-to-overseas-welders-amid-scottish-skills-gap/
  - Hinkley Point C is advertising coded welders on fixed-term contracts (revealed vacancy, no pay shown): https://hpcjobsservice.edfenergy.com/job/HPC-Main-Site-Coded-Welder/1406963933/
  - UKAEA's training arm claims about 50% of welders will retire by 2027 (stated; not supported by Census: 25% aged 55+, young_per_old 0.90): https://oas.ukaea.uk/welding/
  - I found no welding-specific apprenticeship start counts.
- **What specifically:** coded/certified welders (ASME IX / BS EN ISO 9606 pipe and pressure work) for nuclear (HPC, Sizewell C), naval shipbuilding (Rosyth, Clyde, Barrow) and offshore wind foundations. These are a small, often contract and agency-paid share of 5213. The majority are fabrication welders on near-floor pay, which dilutes any niche premium.
- **Verdict:** scarcity at the coded-welder margin is plausible but invisible in the median. It is met by imports and premium contract rates, not occupation-wide pay.

### Sheet metal workers: rebound artefact
- **Repo data:** rel fell from about 0.95 (2011–19) to 0.80 (2020) and 0.83 (2021, n=7k), then recovered to 0.88 (2025). The 2021–25 +0.81 pp/yr is a recovery from a trough plus a smaller code (SOC 2020 5211 has 8–10k jobs, versus 10–14k in SOC 2010).
- The workforce is old (35% aged 55+, young_per_old 0.50), but there is no pay response. Long-run relative pay fell about 0.5 pp/yr.
- **Verdict:** artefact or rebound. The ageing could become scarcity later but has not shown in pay.

### Plasterers and roofers: self-employed trades, employee pay unrepresentative
- **Plasterers:**
  - rel rose 0.95→1.01 over 2011–19 while employee jobs fell 10k→7k. That is composition or supply leaving the employee frame (shift to self-employment and labour-only CIS).
  - 2021–25: flat to down (0.94→0.91 in 2025; a single-year dip on n=7k).
  - The Census shows 64k plasterers, 83% self-employed, so ASHE covers about 7k employees.
- **Roofers:**
  - rel was 0.93 in 2011 and 0.88 in 2025. Employee jobs grew (12k→16k→13k) with no relative pay gain.
  - 71% self-employed (46k workers).
- **Verdict:** no scarcity in employee pay. The real market price is the self-employed day rate, which ASHE does not observe. The repo's CPI service prices (decorator, carpenter, plumber) all show customer prices growing slower than earnings, which points the same way for the finishing trades.

### Bricklayers and scaffolders: why "shortage" trades show falling relative pay
- **1. Self-employment means ASHE watches a minority.**
  - Bricklayers: 78% self-employed. The Census counts 63k workers, while ASHE has about 10k employee jobs, so roughly 1 in 6.
  - Housebuilders buy bricklaying as labour-only price-work through CIS subcontract gangs. Shortage claims (FMB surveys: 60% of builders report delays hiring bricklayers, stated) refer to that market, whose prices are not in ASHE.
  - Employees on PAYE are the residual: smaller firms, maintenance, local authorities.
  - Scaffolders are 39% self-employed, but with a very young workforce (young_per_old 2.2) and low training barriers (CISRS card). This is the "easy entry" quadrant.
- **2. Demand fell 2023–25.**
  - In October 2023, Hudson Contract payroll data (the largest CIS payroll firm, so revealed) showed a "marked decline in workload for bricklayers": https://hudsoncontract.co.uk/industry-insight/news/freelance-builder-pay-trends-october-2023
  - The S&P/CIPS construction PMI recorded subcontractor prices falling for the first time since July 2020 (around late 2023; stated, survey): https://constructionenquirer.com/?p=480570
  - Housebuilders asked subcontractors to cut rates (Bellway report): https://sharecast.com/amp/news/news-and-announcements/bellway-asks-subcontractors-to-cut-rates---report--7577661.html
  - Completions in 2025 were the lowest since 2014–15 (Savills/BCIS citing ONS), and MHCLG net additions in 2025–26 were 196,900 (−6% y/y): https://www.gov.uk/government/news/new-homes-england-2025-to-2026-housebuilding-statistics-published
  - Scaffolding demand also fell with London office new starts (−42%, winter 2024 Deloitte) and housebuilding. ScaffMag reports subcontractor pay dips: https://scaffmag.com/scaffolding-news/subcontractor-pay-dips-as-weather-hits-sites-but-wider-pressures-loom
- **3. Migration route open.**
  - The MAC recommended adding bricklayers and masons (and welders) to the Shortage Occupation List in 2020. Bricklayers were among the few medium-skill trades listed from 2021, and per the brief they remain on the 2024 Immigration Salary List. Unofficial visa sites confirm 5313 is listed; I did not verify against gov.uk.
  - Repo visa intensity for bricklayers and masons is 12.3 per 1,000 jobs, the highest in this group.
  - Sources: https://www.constructionenquirer.com/2020/09/29/government-told-to-let-in-overseas-bricklayers-and-welders/ ; https://www.thefis.org/no-help-from-the-mac-in-latest-review-of-the-shortage-occupation-list/
- **4. Code-change artefact.** About a third of the 2021–25 fall is the high 2021 base:
  - Scaffolders' rel jumped from 1.11 to 1.20 at the code change.
  - The new bricklayer-only code started at rel 1.00 versus the 0.86 low of 2020.
  - Measured from 2018–19, scaffolders fall about −0.8 pp/yr and bricklayers about −0.7 pp/yr: still declines, but not −3.4.
- **Verdict:** shortage claims were a 2021–22 boom-time story in the self-employed price-work market. By 2023–25 revealed demand had fallen. Employee relative pay shows no scarcity in either window.

### Tyre, exhaust and windscreen fitters: floor-driven
- NLW× was 1.13 (2021), 1.22 (2022), 1.09 (2023), 1.14 (2024) and 1.15 (2025); 2011–19 sat at 1.13–1.33. p25 in 2025 is £12.88, 1.05× the NLW.
- Relative gains (rel 0.72→0.78) are just the NLW outpacing average pay. Jobs fell 18k→11k (2023) and then recovered to 15k.
- Windscreen fitting now involves ADAS camera calibration (Thatcham: up to +123% on a windscreen job, 2017), but this is not visible in pay.
- **Verdict:** floor-driven.

## What specifically (sub-roles, places, employers)
- **Crane:** tower crane operators in London and city-centre high-rise sites (specialist hire firms), aged 50+, with CPCS/NPORS cards. Not port or gantry operators, as far as can be judged.
- **Body repair:** insurer-network (DRP) bodyshops and consolidators; panel beaters and paint technicians with ADAS, aluminium or EV (high-voltage) competence. Pay is passed through from insurers, so customers ultimately pay via premiums (+25% in 2023).
- **Welding:** coded pipe and pressure welders for naval yards (Rosyth, Clyde), nuclear new-build (HPC, Sizewell C) and offshore wind. Contract and agency rates sit outside the 4-digit median.
- **Bricks, scaffolding, plaster, roofing:** the true price is the CIS day rate or price-work rate. ASHE employee data can't test shortage claims for these trades. Hudson Contract monthly payroll data is the best revealed source (not extracted here).

## Caveats
- All repo evidence is **employee** hourly pay excluding overtime. For crane drivers (about 50 paid hours a week) and welders, overtime and contract premiums are excluded. Self-employed earnings, which are the majority for bricks, plaster and roofing, are not observed.
- Cells are small (5–20k jobs) and several CVs are 8–11%. Single-year moves of ±0.05 rel are within noise.
- 2020 is distorted by COVID/furlough. The 2020/21 SOC switch changes scaffolder and bricklayer populations.
- External claims of shortages (FMB, IMI, UKAEA, ABI's "technician shortage") are **stated**. The ABI payout figures, Hudson payroll data, MHCLG housing statistics and Babcock's overseas hiring are **revealed or administrative**.
- Not found: a UK bodyshop labour-rate series (insurer-agreed £/h), a UK tower crane count, welding apprenticeship starts, and the official gov.uk text of the 2024 ISL for 5313.

## Sources
- ASHE Table 14 2011–2025 (data/raw/ashe14_*), output/census_overlay.csv, output/real_pay_*.csv, output/service_prices.csv (repo).
- ABI 2023 record payouts: https://insurancebusinessmag.com/uk/news/breaking-news/2023-a-record-year-for-motor-payouts--abi-484163.aspx
- ABI 2024 £11.7bn: https://www.abi.org.uk/media-hub/news-post/motor-claims-hit-record-117-billion-in-2024
- ABI Q2 2026 (Weightmans summary): https://www.weightmans.com/media-centre/news/the-growing-cost-of-motor-claims-insights-from-abi-data/
- What Car? garage labour rates (Apr 2023): https://www.bodyshopmag.com/?p=42993
- IMI ADAS gap: https://bodyshopmag.com/?p=45139 ; Thatcham ADAS course: https://www.fleetnews.co.uk/news/latest-fleet-news/2019/10/25/thatcham-research-unveils-imi-accredited-adas-repair-course
- NBRA COVID labour rate ask (2020): https://www.repairerdrivennews.com/2020/05/22/u-k-collision-repairers-suggest-charges/
- CPCS issues: https://www.constructionenquirer.com/2020/01/29/industry-in-uproar-as-plant-skills-card-chaos-continues/ ; https://www.scottishconstructionnow.com/articles/construction-plant-competence-scheme-card-scheme-not-fit-for-purpose
- Deloitte London Office Crane Survey: https://www.deloitte.com/uk/en/about/press-room/winter-twenty-twenty-four-london-office-crane-survey.html ; https://www.deloitte.com/uk/en/about/press-room/deloitte-s-london-crane-survey-summer-2023.html
- Babcock overseas welders: https://ukdefencejournal.org.uk/babcock-turns-to-overseas-welders-amid-scottish-skills-gap/
- HPC coded welder vacancy: https://hpcjobsservice.edfenergy.com/job/HPC-Main-Site-Coded-Welder/1406963933/
- UKAEA welding: https://oas.ukaea.uk/welding/
- Hudson Contract Oct 2023: https://hudsoncontract.co.uk/industry-insight/news/freelance-builder-pay-trends-october-2023
- Subcontractor prices fall (PMI): https://constructionenquirer.com/?p=480570
- Bellway rate cuts: https://sharecast.com/amp/news/news-and-announcements/bellway-asks-subcontractors-to-cut-rates---report--7577661.html
- ScaffMag subcontractor pay: https://scaffmag.com/scaffolding-news/subcontractor-pay-dips-as-weather-hits-sites-but-wider-pressures-loom
- MHCLG net additions 2025–26: https://www.gov.uk/government/news/new-homes-england-2025-to-2026-housebuilding-statistics-published ; Savills supply update: https://www.savills.co.uk/research_articles/229130/387838-0/english-housing-supply-update-q4-2025
- MAC 2020 SOL (bricklayers, welders): https://www.constructionenquirer.com/2020/09/29/government-told-to-let-in-overseas-bricklayers-and-welders/ ; https://www.thefis.org/no-help-from-the-mac-in-latest-review-of-the-shortage-occupation-list/
