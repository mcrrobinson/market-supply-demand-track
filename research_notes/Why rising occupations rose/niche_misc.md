# Why niche "risers" rose: miscellaneous occupations

Scope: insurance underwriters, vehicle & parts sales, butchers, company secretaries, debt collectors, parking enforcement, market research interviewers, bus & coach drivers, undertakers/mortuary, publicans. Plus four extras from my own scan of `w_soc2010/w_soc2020/w_long` (jobs < 60k, positive in both windows or the long one, outside the other agents' fields): cleaning & housekeeping supervisors (6240), housekeepers (6231), bakers (5432), chemical process operatives (8114→8113). Farm workers (9111) also checked.
Written 2026-11-02. Repo data = ASHE Table 14.6a (hourly pay excl. overtime), 14.6b (CVs) and 14.9a (paid hours), 2011–2025. Scripts and CSVs are in the scratchpad (`niche/misc/series.py`, `bench.py`, `series.csv`, `bench.csv`).

## Summary: verdicts

**Bottom line: none of the 14 shows lasting, demand-led scarcity in pay.** Most just followed the minimum wage. The rest are recoding or furlough artefacts, one-year jumps, or bargaining that restored relative pay lost in 2020–22.

A second test is used throughout, because the NLW-multiple check alone is too blunt here. For each occupation I found the **all-employee pay percentile it sat at in the start years**, then compared its growth with that percentile's growth ("excess over percentile", pp/yr). The all-employee median rose more slowly than the floor, so every percentile below about p40 gained on the median automatically. For example, p30 went from 0.75× to 0.80× the median between 2011 and 2025. A positive headline_rel for a p25–p35 job is therefore expected even with no scarcity at all.

| Occupation (codes) | Headline rel (repo) | NLW multiple 2011→2019→2025 | Excess over own percentile, pp/yr (11–19 / 21–25 / long) | Verdict |
|---|---|---|---|---|
| Vehicle & parts sales (7115) | +1.25 / policy-bound / +0.72 | 1.38→1.28→1.19 | +0.96 / +1.26 / **+0.20** | **Floor-driven long-run.** Real but modest gain over 2011–19, then lost since 2019. The 2021–25 gain is from a furlough-depressed 2021 base. |
| Butchers (5431) | +0.55 / +0.06 (p75) / +0.46 | 1.34→1.22→1.11 | +0.18 / −1.13 / −0.14 | **Floor-driven.** Migration channel held pay down (visa rate 14.6 per 1k jobs). |
| Bus & coach drivers (8213→8212) | +0.15 / +2.21 | 1.66→1.44→1.33 | +0.09 / +1.92 / −0.06 | **Bargaining-led restoration.** Relative pay was 0.89× the median in 2011, 0.84× in 2021–22, 0.91× in 2025: flat over 14 years. |
| Insurance underwriters (3533→3532) | +0.20 / +0.47 | 2.53→2.27→1.90 | +0.37 / +1.06 / −0.58 | **Noise / one-year jump.** The 2021–25 gain is all in 2025 (+17.6% in one year, CV 7.6). Relative pay fell 1.41→1.25 at the code change. |
| Company secretaries (4214) | −2.20 / +2.06 | 1.88→1.41→1.31 | −2.22 / +1.91 / −0.80 | **Composition plus noise.** Headcount halved in 2011–19, small part-time sample (~21 h/wk, CV 6–8%). The 2025 ID-verification rule post-dates April 2025. Not scarcity. |
| Debt/rent/cash collectors (7122) | −0.33 / NLW / +0.48 | 1.44→1.21→1.23 | −0.54 / +1.22 / +0.07 | **Floor plus composition** (jobs 21k→11k). The 2021–25 gain is mostly one jump in 2025 (+10%). |
| Parking/civil enforcement (9242→6312) | −0.69 / +1.29 | 1.47→1.23→1.20 | −0.86 / +0.61 / −0.18 | **Floor plus public-sector flat-rate bargaining** (NJC national council pay deals). |
| Market research interviewers (7215→7214) | +1.58 / n.a. | 1.40→1.22→1.12 | +1.21 / n.a. / −0.03 | **Noise plus composition.** 6–11k jobs, 17 h/wk; the 2012 low point drives the result. The job is disappearing (3–4k jobs by 2024–25). |
| Undertakers/mortuary (6148→6138) | −0.41 / +0.12 | 1.64→1.37→1.16 | −0.48 / −0.48 / −0.77 | **No pay scarcity** despite an old workforce (44% aged 55+). Pay was compressed toward the floor. |
| Publicans (1224→1223) | n.a. / +1.95 | 1.62→1.46→1.29 | −0.64 / +1.58 / −0.11 | **Artefact.** The 2021 base is furlough-depressed (0.76× the median, against 0.91× in 2019), and SOC 2020 1223 has 2× the 2019 headcount. Falling since 2022. |
| Cleaning & housekeeping supervisors (6240) | +0.16 / +1.97 (p75) / +0.76 | 1.34→1.17→1.17 | −0.24 / +0.90 / +0.15 | **Floor-driven.** Holds a constant ~1.15–1.18× NLW supervisory differential. Jobs are rising (demand up, but price set by the floor). |
| Housekeepers (6231) | +0.32 / +1.24 / +0.51 | 1.24→1.10→1.05 | −0.33 / −0.60 / −0.34 | **Floor-driven** (p25 = 1.01× NLW). |
| Bakers (5432) | +0.15 / +2.41 (p75) / +0.45 | 1.35→1.18→1.14 | −0.17 / −0.09 / −0.09 | **Floor plus composition** (jobs 28k→13k). |
| Chemical process operatives (8114→8113) | +2.46 / +0.17 | 1.52→1.61→1.28 | +2.41 / +0.04 / +0.10 | **Composition plus artefact.** 2011 is an outlier and jobs fell 35k→22k. Relative pay dropped 1.02→0.91 at the 2021 SOC change. |
| Farm workers (9111) | 0.00 / +1.75 / +0.45 | 1.30→1.12→1.07 | −0.55 / −0.08 / −0.31 | **Floor-driven** (p25 = 1.00× NLW). |

## Data (repo, ASHE)

All-employee percentiles as a multiple of the NLW (the benchmark for spillover):

| | p10 | p20 | p25 | p30 | p40 | median |
|---|---|---|---|---|---|---|
| 2011 | 1.06 | 1.22 | 1.31 | 1.41 | 1.61 | 1.87 |
| 2019 | 1.02 | 1.11 | 1.17 | 1.24 | 1.40 | 1.61 |
| 2025 | 1.02 | 1.08 | 1.12 | 1.18 | 1.30 | 1.47 |

An occupation starting at about 1.4× NLW and falling to about 1.2× NLW (vehicle sales, debt collectors, parking) is exactly what the economy-wide p30 did.

Year-by-year series. Columns: median £/h, NLW multiple, median ÷ all-employee median, jobs (k), mean paid hours. CV is ≤ 8% unless stated; full series including p25/p75 and CVs is in `series.csv`.

**Vehicle & parts sales (7115)**

| | 2011 | 2013 | 2015 | 2017 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| median | 8.21 | 8.44 | 8.79 | 10.25 | 10.48 | 9.41 | 10.57 | 11.23 | 12.32 | 13.60 | 14.53 |
| ×NLW | 1.38 | 1.36 | 1.35 | 1.37 | 1.28 | 1.08 | 1.19 | 1.18 | 1.18 | 1.19 | 1.19 |
| ÷all | 0.74 | 0.73 | 0.75 | 0.83 | 0.79 | 0.69 | 0.75 | 0.76 | 0.77 | 0.80 | 0.81 |
| jobs | 14 | 13 | 10 | 16 | 15 | 14 | 14 | 12 | 13 | 16 | 16 |

- The step-up came in 2016–17 (0.75→0.83) and has not grown since.
- Since 2021 the NLW multiple has been fixed at 1.18–1.19, a textbook floor-tracker. The repo's 2021–25 window is already "policy-bound".
- The 2020 dip and the 2021 base are COVID-affected: showrooms in England were closed until 12 April 2021, and ASHE 2020–21 includes furloughed employees (table footnote).

**Butchers (5431)**: ×NLW 1.34 (2011), 1.19 (2016), 1.22 (2019), 1.18 (2022), 1.11 (2025). ÷all 0.72→0.76→0.76. Jobs 28k→33k (2021)→25k. Hours 39→37.

**Bus & coach drivers (8213→8212)**

- ÷all: 0.89 (2011), 0.90 (2015), 0.90 (2019), **0.83 (2020), 0.84 (2021), 0.84 (2022)**, 0.88 (2023), 0.88 (2024), 0.91 (2025).
- Median by year 2021–25: 11.75, 12.37, **14.00 (+13% in one year)**, 15.03, 16.20.
- Jobs 127k (2019)→97k (2021)→80k (2023)→95k (2025). CV ~1–2%, so this is a precise series.
- Reading: the 2021–25 "rise" is recovery from a 2020–22 trough, through the 2023 settlement round. The long-window excess is −0.06.

**Insurance underwriters (3533→3532)**

- Median 2019–2025: 18.63, 18.13, 17.57, 17.15, 18.81, 19.68, **23.14**.
- p75 in 2024 26.33, in 2025 32.49.
- ÷all: 1.52 (2014), 1.41 (2019), 1.25 (2021), 1.15–1.18 (2022–24), 1.29 (2025).
- Jobs 20k→29k between 2021 and 2023. That is where the repo's hours +8.4 comes from: a level shift, possibly reclassification or real growth in delegated-authority/MGA business.

**Company secretaries (4214)**

- ÷all: 1.01 (2011), 0.92 (2013), 0.89 (2016), 0.88 (2019), 0.88 (2021), 0.85 (2022), 0.88 (2023), 0.94 (2024), 0.90 (2025).
- Jobs 30k→15k (2011–19), 12–17k after.
- Hours about 21/week: a part-time, small-employer occupation.
- No jump at the code change (renamed "…and administrators", ratio unchanged), so not a recoding artefact. The 2021–25 move is +0.05 on the ratio, within the noise of a 13k-job cell.

**Debt collectors (7122)**: ×NLW flat at 1.21–1.23 from 2016 to 2025 except 2020. ÷all 0.77 (2011)→0.75 (2019)→0.80 (2024)→0.84 (2025). The 2025 jump, 13.60→14.97, is a single year. Jobs 21k→11k.

**Parking enforcement (9242→6312)**: ×NLW 1.47–1.50 (2011–13), 1.23–1.25 (2016–19), 1.19–1.24 (2021–25). Flat on the floor since 2016. Jobs 11–18k with noise (18k in 2022).

**Market research interviewers (7215)**: median 8.32, 7.56, 8.15 … 10.62, 9.98 (2011–19). CV 4.9–7.9%, jobs 6–11k, about 17 h/wk. SOC 2020 7214: jobs 3–4k, ÷all 0.77.

**Undertakers (6148→6138)**: ÷all 0.88 (2011)→0.85 (2019)→**0.93 (2020, COVID-deaths spike)**→0.80 (2021)→0.79 (2025). ×NLW 1.64→1.16. Jobs 12k→22k: headcount up while relative pay fell, i.e. easy entry.

**Publicans (1224 SOC 2010 → 1223 SOC 2020)**

- SOC 2010: 10–16k jobs, CV 6–13% (noisy). ÷all 0.82–0.93.
- SOC 2020: 2021 has 24k jobs at 0.76; 2022 has 18k at 0.94; 2025 has 9k at 0.88.
- So the 2021–25 +1.95 is mostly 2021→2022, which is furlough recovery (pubs reopened indoors 17 May 2021, after the ASHE reference date).
- NLW multiple falls every year after 2022 (1.46→1.29).
- The repo's −17% hours line combines a genuine fall in managed-pub headcount with a 2021 cell that looks over-inflated.

**Cleaning supervisors (6240)**: ×NLW 1.34 (2011)→1.15–1.18 every year 2016–2025. Jobs 41k→54–59k.
**Housekeepers (6231), bakers (5432), farm workers (9111)**: p25 at 1.00–1.08× NLW throughout.
**Chemical process operatives**: ÷all 0.82 (2011), 0.90 (2012), 1.04 (2018), 1.02 (2020) | 0.91 (2021), 0.84 (2023), 0.87 (2025). Visible break at the code change.

Other repo signals:
- **Sponsored visa rate (2025, per 1k jobs).** Butchers 14.6 is above the repo's VISA_HIGH of 10, so overseas hiring is a material channel. Bakers 4.2, underwriters 2.0, all others ≤ 1.
- **Census 2021.** Share aged 55+: undertakers 44%, bus drivers 40%, housekeepers 35%, parking 32%. Self-employed share: publicans 38%, bakers 27%, farm workers 24%. ASHE misses the self-employed (sole-trader publicans and bakers).

## Causes per occupation (external sources, which the repo data does not show)

**Bus & coach drivers: bargaining after a real post-COVID shortfall.**
- DfT BUS07 (administrative data) puts England local-bus operator staff at about 104k FTE in March 2016 and 87k in March 2023 ([gov.uk BUS07](https://www.gov.uk/government/statistical-data-sets/bus07-employment); figures as reported by [CBW](https://cbwmagazine.com/?p=122095)). Repo ASHE jobs show the same drop: 127k→80k by 2023.
- PCV practical tests were low in 2021/22: about 4,096 ([route-one citing DVSA](https://www.route-one.net/news/pcv-driving-test-numbers-in-long-term-fall-but-pass-rate-increasing/); official tables DRT421A at [gov.uk PCV test data](https://www.gov.uk/government/statistical-data-sets/driving-test-and-theory-test-data-passenger-carrying-vehicles-pcv)). Caveat: tests run by operators' own delegated examiners are excluded, so this count understates the training pipeline.
- Pay rose through company-level, strike-backed deals rather than a national agreement. Examples, Unite sources (stated): Stagecoach Hull £13→£13.50 (2022–23), Stagecoach Merseyside £14.20 (Jan 2023), Stagecoach West Scotland +11.5%, Stagecoach Warwickshire +13.3%, Stagecoach Manchester (Aug 2023), Arriva Yorkshire more than doubling a 4% offer ([route-one](https://www.route-one.net/news/stagecoach-hull-strike-ends-with-two-year-21-pay-deal/), [Unite](https://sharepoint.unitetheunion.org/news-events/news/2023/august/stagecoach-manchester-strikes-off-after-unite-secures-significant-pay-rise), [Express & Star](https://www.expressandstar.com/uk-news/stagecoach-drivers-end-strike-action-after-115-pay-uplift-agreed-5689722)). Later: First Manchester about 20% and Bee Network operators 12% over two years in 2025 ([Unite](https://sharepoint.unitetheunion.org/news-events/news/2025/october/first-manchester-strikes-called-off-after-exceptional-pay-deal-won), [bus-news](https://bus-news.com/bee-network-strikes-called-off-following-excellent-pay-deal/)).
- The 2023 +13% in ASHE matches this settlement round.
- Net effect: the deals restored drivers' 2011–19 relative position (about 0.90× the median) rather than raising it.
- Bee Network franchising (Greater Manchester, phased from Sept 2023) is too local, and too recent, to move a UK-wide median.

**Vehicle & parts sales: floor-tracking plus a 2016–17 step.**
- ASHE gross pay includes incentive pay (bonus, piecework, commission) earned in the survey pay period; arrears are excluded ([ONS ASHE interpretation guide](https://www.ons.gov.uk/employmentandlabourmarket/peopleinwork/earningsandworkinghours/methodologies/guidetointerpretingannualsurveyofhoursandearningsasheestimates)). So commission paid in April is in the hourly figure, and April-month sales volumes can move it.
- The repo's annual incentive table (14.8a) is suppressed ("x") for 7115, so the commission share cannot be checked directly.
- The 2016–17 step coincides with record new-car registrations (2016 peak). The 2020 dip coincides with lockdown commission collapse and furlough.
- Agency sales models (Mercedes UK from 2023; BMW/MINI delayed) convert dealer margins into fixed fees ([Autocar](https://zephr.autocar.co.uk/car-news/business-car-sales/mercedes-agency-switch-means-more-profit-fewer-sales), [BDO](https://www.bdo.co.uk/en-gb/insights/industries/retail-and-wholesale/agency-model-versus-franchise), [bmwblog](https://www.bmwblog.com/2025/02/11/bmw-agency-model-delay-uk-2026/)). That should, if anything, flatten commission. I found no revealed source on salesperson pay under agency.
- Since 2021 the median has been pinned at 1.19× NLW. That points to basic-plus-small-commission structures indexed to the floor, not bidding for scarce sellers.

**Butchers: floor-driven; migration absorbed the shortage.**
- MAC's 2020 SOL review recommended adding 5431 Butchers UK-wide ([MAC SOL 2020 report](https://assets.publishing.service.gov.uk/government/uploads/system/uploads/attachment_data/file/927352/SOL_2020_Report_Final.pdf); [Lewis Silkin summary](https://www.lewissilkin.com/en/insights/mac-publishes-report-recommending-expanded-shortage-occupation-lists)). This **verifies** the brief's claim, but the review was 2020, not 2019.
- In Oct 2021 the government added up to 800 temporary visas for pork butchers via the seasonal route ([Grocery Gazette](https://www.grocerygazette.co.uk/2021/10/15/government-allows-up-to-800-butchers-to-enter-uk-on-temporary-visas/)).
- The MAC's later review rejected adding butchers on the grounds it would entrench poor conditions ([Pig World](https://pig-world.co.uk/?p=75386), stated; date unconfirmed, probably the 2023 SOL review).
- Revealed outcome: a sponsored-visa rate of 14.6 per 1k, and pay sliding toward the floor (1.11× NLW). Shortage was real in 2020–21 but resolved through migration, not price.
- Note: ASHE "butchers" mixes retail craft butchers with meat-plant boners. The plants dominate.

**Insurance underwriters: genuine market growth, but pay has not responded beyond one year.**
- Lloyd's GWP was £36.3bn (2020) and £40.9bn (2021) ([Lloyd's aggregate accounts 2021](https://assets.lloyds.com/media/fab4a7c7-eaeb-4ea2-aea4-bbe3f3e9b823/Lloyd's_Aggregate%20Accounts%202021_final.pdf)), then £52.1bn (2023) and about £55.5bn (2024).
- Delegated authority (coverholders/MGAs) is about 39–40% of premium; MGA premium more than doubled 2020–24 (Moody's via [Reinsurance News](https://www.reinsurancene.ws/delegated-underwriting-reshapes-global-insurance-markets-moodys-finds/), [Insurance Journal](https://www.insurancejournal.com/magazines/mag-features/2024/10/21/797417.htm)).
- That fits the ASHE jobs rise (20k→29k). But relative pay drifted down from 2014 to 2024. The 2025 jump (median +17.6%, p75 +23%) is one year in a 27k-job cell with CV 7.6. **Watch ASHE 2026 before calling this scarcity.**

**Company secretaries: no current cause found in pay.**
- ECCTA identity verification began on 18 Nov 2025, with ACSP registration from 18 Mar 2025 and voluntary IDV from 8 Apr 2025 ([gov.uk](https://www.gov.uk/government/news/companies-house-confirms-identity-verification-rollout-from-18-november-2025.), [ICAEW](https://www.icaew.com/regulation/aml-supervision/aml-resources/acsp-and-id-verification)). It post-dates the April 2025 ASHE reference date, so it **cannot explain 2021–25**.
- ACSPs are mainly accountants, solicitors and formation agents (other SOC codes), so any compliance demand would show up there.
- The 2011–19 collapse (30k→15k jobs, relative pay −0.13) looks like the job being absorbed into general admin and software (online filing, Companies House digital services). Survivors are part-time, small-company roles.

**Parking enforcement: floor plus public-sector flat-rate bargaining.**
- Many civil enforcement officers are council employees on the NJC pay spine, which awarded flat amounts:
  - £1,925 on all points from Apr 2022, with point 1 deleted in Apr 2023;
  - £1,925 on points 2–43 from Apr 2023;
  - £1,290 on points 2–43 from Apr 2024.
- Sources: [ASCL 2022](https://ascl.org.uk/Help-and-Advice/my-employment-pay-conditions-and-pension/Pay-and-conditions/NJC-Pay-Award-2022), [Devon 2023](https://www.devon.gov.uk/schcomms/sc/112023-8435/), [Devon 2024](https://www.devon.gov.uk/schcomms/?p=8585).
- Flat awards give 10%+ to low grades. They were settled in Oct–Nov each year and backdated, so April ASHE picks each one up a year late (arrears are excluded). Private contractors on council contracts track the NLW or London Living Wage.
- Hence the pattern: ×NLW flat at about 1.2, and a 2021–25 excess of +0.6 that mirrors NJC compression. This is a bargaining/policy effect, not scarcity.

**Publicans: supply leaving plus furlough artefact.**
- ONS IDBR shows pub numbers fell from about 50k (2008) to 39k (2018), concentrated in small independents, while employment shifted to big food-led chains ([ONS Economies of ale](https://www.ons.gov.uk/businessindustryandtrade/business/activitysizeandlocation/articles/economiesofalesmallpubscloseaschainsfocusonbigbars/2018-11-26)).
- The employee-manager group is increasingly chain/managed-house staff, which is a composition shift.
- The 2021 cell was taken while pubs were outdoor-only and staff were furloughed, so it is depressed.

**Undertakers/mortuary: no price signal despite ageing.**
- The CMA funerals market investigation (final report 18 Dec 2020; Order 16 Jun 2021) imposed price transparency, and prices have since been stable ([CMA](https://gov.uk/government/news/cma-publishes-final-report-in-funerals-market-investigation), [CMA review](https://assets.publishing.service.gov.uk/media/6893220c039176aec5e8962b/Funerals_market_review.pdf)).
- Customer-price pressure is capped and headcount rose (12k→22k), so the older workforce is not yet producing scarcity pay. The 2020 spike is excess-deaths overtime/premia (hours 34.4).

**Debt collectors, market research interviewers, bakers, chemical operatives: composition.**
- In all four, headcount roughly halved: collections went digital; face-to-face fieldwork moved online; craft baking was replaced by plant and in-store bake-off; chemicals shrank.
- The remaining, slightly better-paid core raises the median. No external scarcity cause is needed.
- For chemicals I did not verify specific closures (e.g. Grangemouth); the break at the 2021 code change dominates in any case.

**Cleaning supervisors, housekeepers, farm workers: floor.**
- Pay is set as a fixed differential over the NLW (supervisors about +15%).
- Cleaning-supervisor jobs grew (41k→54k), so there is demand, but it has been met at the floor-plus-differential price.

## What specifically
- **Bus:** urban big-group operators (Stagecoach, First, Arriva, Go-Ahead, Metroline); the 2022–23 strike round in the North West, Yorkshire, Midlands and Scotland. ASHE cannot split bus from coach drivers; coach drivers are more seasonal and part-time.
- **Underwriters:** London/Lloyd's specialty and MGA delegated-authority growth is the plausible locus. The 2025 p75 jump suggests the top end.
- **Butchers:** meat processing plants, especially pork in 2021, rather than high-street shops.
- **Parking:** council-employed CEOs on the NJC spine, against contractor staff on the NLW/LLW.

## Caveats
- ASHE 2020 and 2021 include furloughed employees (table footnote). Any 2021 start point for hospitality, retail or transport is biased down, which inflates 2021–25 growth (publicans, vehicle sales, bus).
- Many cells are 10–20k jobs with CVs of 5–13%. The repo's 2-year endpoint averaging helps, but single-year jumps (underwriters 2025, debt collectors 2025) still drive the 2021–25 numbers.
- The benchmark percentile method assumes an occupation's pay distribution moves like the economy-wide percentile at its position. That is reasonable for spillover but crude for occupations with collective agreements.
- The brief labelled 1223 as publicans for SOC 2010. In SOC 2010, 1223 is restaurant managers; publicans are **1224**, and I used 1224. Parking SOC 2010 is **9242**, not 6315. Market research interviewers in SOC 2020 are **7214**.
- External bus-pay figures are Unite press releases (stated, union framing). Agency-model and MGA sources are trade press. Administrative sources: DfT BUS07, DVSA DRT421, ONS IDBR, CMA, MAC, Companies House/gov.uk, NJC circulars.

## Sources
- Repo: data/raw/ashe14_2011…2025 (Tables 14.6a, 14.6b, 14.9a, 14.8a); output/census_overlay.csv; output/real_pay_soc2020.csv (visa_rate_25); scratchpad niche/w_*.csv.
- ONS ASHE guide: https://www.ons.gov.uk/employmentandlabourmarket/peopleinwork/earningsandworkinghours/methodologies/guidetointerpretingannualsurveyofhoursandearningsasheestimates
- MAC SOL 2020: https://assets.publishing.service.gov.uk/government/uploads/system/uploads/attachment_data/file/927352/SOL_2020_Report_Final.pdf ; https://www.lewissilkin.com/en/insights/mac-publishes-report-recommending-expanded-shortage-occupation-lists ; https://pig-world.co.uk/?p=75386 ; https://www.grocerygazette.co.uk/2021/10/15/government-allows-up-to-800-butchers-to-enter-uk-on-temporary-visas/
- DfT BUS07: https://www.gov.uk/government/statistical-data-sets/bus07-employment ; https://cbwmagazine.com/?p=122095
- DVSA PCV tests: https://www.gov.uk/government/statistical-data-sets/driving-test-and-theory-test-data-passenger-carrying-vehicles-pcv ; https://www.route-one.net/news/pcv-driving-test-numbers-in-long-term-fall-but-pass-rate-increasing/
- Bus pay deals: https://www.route-one.net/news/stagecoach-hull-strike-ends-with-two-year-21-pay-deal/ ; https://sharepoint.unitetheunion.org/news-events/news/2023/august/stagecoach-manchester-strikes-off-after-unite-secures-significant-pay-rise ; https://www.expressandstar.com/uk-news/stagecoach-drivers-end-strike-action-after-115-pay-uplift-agreed-5689722 ; https://sharepoint.unitetheunion.org/news-events/news/2025/october/first-manchester-strikes-called-off-after-exceptional-pay-deal-won ; https://bus-news.com/bee-network-strikes-called-off-following-excellent-pay-deal/
- Agency model: https://zephr.autocar.co.uk/car-news/business-car-sales/mercedes-agency-switch-means-more-profit-fewer-sales ; https://www.bdo.co.uk/en-gb/insights/industries/retail-and-wholesale/agency-model-versus-franchise ; https://www.bmwblog.com/2025/02/11/bmw-agency-model-delay-uk-2026/
- Lloyd's/MGA: https://assets.lloyds.com/media/fab4a7c7-eaeb-4ea2-aea4-bbe3f3e9b823/Lloyd's_Aggregate%20Accounts%202021_final.pdf ; https://www.reinsurancene.ws/delegated-underwriting-reshapes-global-insurance-markets-moodys-finds/ ; https://www.insurancejournal.com/magazines/mag-features/2024/10/21/797417.htm
- Companies House IDV: https://www.gov.uk/government/news/companies-house-confirms-identity-verification-rollout-from-18-november-2025. ; https://www.icaew.com/regulation/aml-supervision/aml-resources/acsp-and-id-verification
- NJC pay: https://ascl.org.uk/Help-and-Advice/my-employment-pay-conditions-and-pension/Pay-and-conditions/NJC-Pay-Award-2022 ; https://www.devon.gov.uk/schcomms/sc/112023-8435/ ; https://www.devon.gov.uk/schcomms/?p=8585
- ONS pubs: https://www.ons.gov.uk/businessindustryandtrade/business/activitysizeandlocation/articles/economiesofalesmallpubscloseaschainsfocusonbigbars/2018-11-26
- CMA funerals: https://gov.uk/government/news/cma-publishes-final-report-in-funerals-market-investigation ; https://assets.publishing.service.gov.uk/media/6893220c039176aec5e8962b/Funerals_market_review.pdf
