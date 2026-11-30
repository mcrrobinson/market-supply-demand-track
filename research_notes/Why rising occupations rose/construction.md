# Why construction rose: professions and trades

As of 2026-11-02. Sources: repo outputs (`output/real_pay_*.csv`, `census_overlay.csv`, `service_prices.csv`), raw ASHE Table 14 2011–2025 read with `analysis/real_pay.load_year` (14.6a hourly excl. overtime, CV ≤ 10% filter, 14.9a hours, 14.11a overtime), and raw CPI price quotes. The scratch scripts are in `/tmp/claude-1000/-home-matt-market-supply-demand-track/982c5a36-b1b8-4752-86ad-a9ac457d62d8/scratchpad/construction/` (`yby.py`, `cpi.py`, `cpi2.py`). **[Repo]** marks what the project's data shows. **[Ext]** marks what outside sources say.

## Summary

1. **The premise holds only in part.** Construction did *not* "consistently" beat the UK average. Over 2011–25 every continuous construction code ran behind the all-employee median: 5319 −0.63pp/yr, decorators −0.19, electricians −0.79, construction production managers (1122) −0.80. In the SOC 2010 window (2011→19) professionals and most trades lost ground slowly. The outperformance sits **in the SOC 2020 window (2021→25), in three codes**: 5319 construction & building trades n.e.c. (+3.07pp/yr, hours +11%/yr), 2455 construction project managers (+1.48, hours +9.9) and 5323 painters & decorators (+1.34, hours +4.3). Carpenters gained a little (+0.48). QS (−2.79), civil engineers (−1.83), architects (−2.69), 1122 (−0.92), plumbers (−1.32) and electricians (−0.09) did not.
2. **[Repo] Most of the 2021–25 gain is catch-up from a 2019–21 low, not new highs.** 5319's pay relative to the all-employee median fell from 1.05 (2011) to 0.87 (2020–21), then recovered to 0.95 (2025). That is about its 2015–16 level. Decorators went 0.93 (2011) → 0.79 (2020) → 0.88 (2025). Construction professionals as a group fell steadily, from 1.60× (2011–19) to 1.39× (2025), as the National Living Wage (NLW) and broad pay compression narrowed every above-median premium.
3. **[Repo] For 5319 and 2455 the "hours" growth is headcount, and composition is a large part of the pay story.** Hours per job were flat (5319 at 39.0 hours in both 2021 and 2025; overtime about 1.6h). Employee jobs rose 31→45k (5319) and 24→43k (2455, almost all in 2021–23). The p75 rose faster than the median: 5319 p75 relative went 0.71 → 0.83. Self-employed builders moving onto payroll (the pandemic switch to employee status, IR35 from April 2021, firms favouring direct employment) and SOC 2020 coding settling in after 2021 fit this better than a pure demand spike.
4. **[Ext] Demand and supply both tightened in 2021–23.** Private housing repair, maintenance and improvement (RM&I) ran about 17–18% above its pre-pandemic level in early 2022. Material prices were up 24% year on year in mid-2022. Construction vacancies were 65% above the early-2020 level (MAC, March 2023). Self-employed construction workers fell 16% (914k → 765k, Q1 2020 → Q1 2021). The MAC put bricklayers, roofers, carpenters, plasterers and **5319** on the Shortage Occupation List (SOL) from August 2023. Since then demand has cooled: net additional dwellings fell 6% in 2024–25 to 208,600.
5. **[Repo] The "customer prices are weak" conflict is mostly a data artefact.** In matched outlets (same shop code), **79–86% of plumber and electrician quotes were exactly unchanged 2021→25**, a period when CPI rose about 25%. 32–39% were unchanged 2011→25. The median plumber quote has been £50 since 2021. The quotes behave like rarely-refreshed list or headline rates, not transaction prices. They cannot show what self-employed trades actually earn, so they should not be read as evidence against scarcity. Where quotes did move, they moved at the top (plumber p90 £78 → £94; London median £60 → £104).

## Data findings [Repo]

### Window summaries (from `output/real_pay_*.csv`)

| Code (frame) | Occupation | real_cagr | headline_rel | rel_cagr_p75 | hours_rel | jobs_rel | quadrant |
|---|---|---|---|---|---|---|---|
| 5319 (2020) | Construction & building trades n.e.c. | 4.08 | **+3.07** | +5.11 | **+10.96** | +10.29 | demand growing |
| 2455 (2020) | Construction project managers | 2.49 | **+1.48** | – | **+9.94** | +10.46 | demand growing |
| 5323 (2020) | Painters & decorators | 2.35 | **+1.34** | – | +4.27 | +4.16 | demand growing |
| 5316 (2020) | Carpenters & joiners | 1.49 | +0.48 | +1.63 | −4.85 | −4.63 | supply leaving |
| 5314 (2020) | Roofers | 1.25 | +0.24 | – | +1.95 | +1.21 | demand growing |
| 5241 (2020) | Electricians | 0.91 | −0.09 | +1.15 | −3.58 | −3.37 | demand falling |
| 8159 (2020) | Construction operatives n.e.c. | 0.61 | −0.39 | −0.50 | −0.23 | +0.36 | demand falling |
| 1122 (2020) | Production managers, construction | 0.09 | −0.92 | −1.41 | +0.41 | −0.45 | oversupply |
| 5315 (2020) | Plumbers & HVAC | −0.31 | −1.32 | 0.00 | +0.51 | +0.77 | oversupply |
| 2121 (2020) | Civil engineers | −0.83 | −1.83 | +0.01 | −1.31 | −1.27 | demand falling |
| 5322 (2020) | Floorers & wall tilers | −1.61 | −2.62 | – | −0.76 | +1.58 | demand falling |
| 2451 (2020) | Architects | −1.68 | −2.69 | – | −7.00 | −7.25 | demand falling |
| 2453 (2020) | Quantity surveyors | −1.78 | **−2.79** | −3.73 | −5.07 | −5.54 | demand falling |
| 5330 (2020) | Construction trades supervisors | −0.72 | −1.73 | −0.54 | −7.05 | −7.34 | demand falling |
| 2121 (2010) | Civil engineers 2011→19 | 0.73 | +0.28 | −0.32 | +0.11 | +0.37 | demand growing |
| 2433 (2010) | Quantity surveyors 2011→19 | 0.68 | +0.23 | −0.24 | +3.73 | +3.80 | demand growing |
| 5330 (2010) | Trades supervisors 2011→19 | 1.28 | +0.83 | +0.72 | −2.50 | −2.33 | supply leaving |
| 5315 (2010) | Carpenters 2011→19 | 0.77 | +0.32 | +0.42 | −2.22 | −2.16 | supply leaving |
| 8149 (2010) | Construction operatives 2011→19 | 0.71 | +0.25 | +0.03 | −0.47 | −0.48 | supply leaving |
| 2436 (2010) | Construction PMs 2011→19 | −0.47 | −0.93 | – | +0.88 | +1.10 | oversupply |
| 5319 (2010) | Building trades n.e.c. 2011→19 | −1.29 | −1.75 | – | −2.55 | −2.11 | demand falling |
| 5319 (long) | 2011→25 continuous | 0.09 | −0.63 | – | +0.28 | +0.41 | oversupply |
| 5241 (long) | Electricians 2011→25 | −0.07 | −0.79 | −0.19 | −2.61 | −2.45 | demand falling |

**Code warning:** SOC 2020 renumbered several codes, and some codes in the brief point to the wrong occupations. In SOC 2020, 5314 = roofers, 5315 = plumbers, 5316 = carpenters, 5313 = bricklayers, 2451 = architects, 2453 = QS, 2455 = CPMs and 8159 = construction operatives. SOC 2020 8149 is *assemblers & routine operatives*, 2433 is *actuaries/economists* and 2431 is *management consultants*. None of those three is construction.

### Year by year: median hourly pay (excl. overtime) relative to the all-employee median

SOC 2010 codes run to 2020 and SOC 2020 codes from 2021. **|** marks the classification break. 2020 is depressed by COVID/furlough effects.

| Occupation | 2011 | 2013 | 2015 | 2017 | 2019 | 2020 | \| 2021 | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Building trades n.e.c. (5319) | 1.051 | 1.004 | 1.016 | 0.925 | 0.908 | 0.877 | \| 0.871 | 0.885 | 0.918 | 0.970 | 0.951 |
| Painters & decorators (5323) | 0.926 | 0.907 | 0.917 | 0.898 | 0.880 | 0.794 | \| 0.851 | 0.854 | 0.856 | 0.895 | 0.879 |
| Carpenters (2010: 5315 / 2020: 5316) | 0.949 | 0.956 | 0.994 | 0.977 | 0.977 | 0.888 | \| 0.925 | 0.938 | 0.929 | 0.939 | 0.950 |
| Plumbers (5314 / 5315) | 1.172 | 1.115 | 1.119 | 1.134 | 1.110 | 1.031 | \| 1.080 | 1.040 | 1.058 | 1.033 | 1.006 |
| Electricians (5241) | 1.174 | 1.160 | 1.189 | 1.141 | 1.138 | 1.067 | \| 1.061 | 1.058 | 1.078 | 1.051 | 1.063 |
| Roofers (5313 / 5314) | 0.931 | 0.889 | 0.939 | 0.946 | 0.897 | 0.839 | \| 0.853 | 0.893 | 0.935 | 0.880 | 0.879 |
| Plasterers (5321) | 0.956 | 0.954 | 0.942 | 0.952 | 1.013 | 0.938 | \| 0.935 | 0.965 | – | 0.968 | 0.908 |
| Trades supervisors (5330) | 1.174 | 1.183 | 1.219 | 1.208 | 1.210 | 1.130 | \| 1.199 | 1.196 | 1.150 | 1.136 | 1.138 |
| Construction operatives (8149 / 8159) | 0.842 | 0.817 | 0.853 | 0.764 | 0.837 | 0.809 | \| 0.831 | 0.839 | 0.818 | 0.828 | 0.822 |
| Construction PMs (2436 / 2455) | 1.615 | 1.521 | 1.545 | 1.402 | 1.431 | 1.334 | \| 1.243 | 1.241 | 1.270 | 1.292 | 1.302 |
| Quantity surveyors (2433 / 2453) | 1.649 | 1.615 | 1.690 | 1.637 | 1.633 | 1.632 | \| 1.575 | 1.552 | 1.487 | 1.453 | 1.422 |
| Civil engineers (2121) | 1.515 | 1.574 | 1.610 | 1.597 | 1.546 | 1.496 | \| 1.435 | 1.451 | 1.384 | 1.334 | 1.398 |
| Architects (2431 / 2451) | 1.660 | 1.592 | 1.637 | 1.573 | 1.623 | 1.563 | \| 1.503 | 1.490 | 1.417 | 1.449 | 1.312 |
| Production mgrs construction (1122) | 1.596 | 1.604 | 1.636 | 1.615 | 1.616 | 1.463 | \| 1.443 | 1.518 | 1.519 | 1.462 | 1.417 |

The roofer and plumber rows switch codes at the break (roofers 5313 → 5314, plumbers 5314 → 5315). Each side of the break uses the matching occupation. SOC 2020 bricklayers (5313) were 1.004 in 2021, 1.001 in 2022 and 0.920 in 2025. The all-employee median was £11.07 in 2011, £13.22 in 2019, £14.06 in 2021 and £17.90 in 2025.

**Readings:**
- **Timing.** Trades lost relative ground across 2011–19 (5319 −14%, plumbers −5%, electricians −3%). The 2020 dip is COVID. 5319 then rose steadily, +9% relative over 2021–25, most of it in 2023–24. Decorators rose +3% relative (mostly 2024). Carpenters rose +3%. Plumbers fell 7% and electricians were flat. There is no single "Brexit January 2021" step: the rises land in 2023–24, after the 2021–22 demand surge and during the high-inflation pay rounds.
- **Professionals: a long squeeze, not a premium.** Weighted by jobs, the professional/managerial group was 1.598× (2011) → 1.590× (2019) → 1.456× (2021) → 1.386× (2025). The trades group was 1.054× → 1.032× → 0.988× → 0.987× (flat across 2021–25 on aggregate). Operatives were 0.963× → 0.954× → 0.995× → 0.931×. The 2455 rise from 1.24× to 1.30× is the exception, and it starts from an implausibly low 2021 point: SOC 2010 2436 was 1.33–1.43× in 2017–20. The 2021 mapping error is described under Caveats.
- **Median vs p75.** 5319 p75 relative went 0.710 (2021) → 0.711 → 0.790 → 0.815 → **0.834** (2025), faster than its median. Carpenters (5316) went 0.718 → 0.761. 2455 went 1.035 (2023) → 1.144 (2025). Decorators were flat at about 0.65–0.70. QS fell 1.421 → 1.249, so their upper tail compressed hardest. In 5319 the gains come from the top of the distribution: higher-paid people entering employee status, or genuine premia for experienced all-round builders.

### Headcount and hours (ASHE employee jobs, thousand; mean total paid hours/week)

| Code | 2019 | 2021 | 2022 | 2023 | 2024 | 2025 | hours/job 2021→25 | FT overtime 2021→25 |
|---|---|---|---|---|---|---|---|---|
| 5319 | 33 (SOC 2010) | 32 | 31 | 35 | 43 | 45 | 39.0 → 39.0 | n/a → 1.7 |
| 2455 | 24 (2436) | 24 | 33 | 43 | 40 | 40 | 39.2 → 38.7 | – |
| 5323 | 22 | 20 | 19 | 20 | 21 | 25 | 38.6 → 38.1 | – |
| 5316 carpenters | 79 (5315) | 68 | 64 | 65 | 61 | 59 | 40.8 → 40.1 | 1.3 → 1.7 |
| 2453 QS | 40 (2433) | 50 | 53 | 51 | 44 | 47 | 38.8 → 38.7 | – |
| 2121 civils | 48 | 71 | 73 | 83 | 75 | 70 | 38.8 → 38.4 | – |
| 5241 electricians | 141 | 101 | 117 | 100 | 101 | 105 | 41.5 → 40.6 | 2.2 → 2.4 |

The total-hours growth in 5319, 2455 and 5323 comes **entirely from more employee jobs**. Hours per worker and overtime were flat or falling. Long-run overtime fell in electricians (3.2 → 2.4h) and supervisors (4.0 → 2.2h), so there is no sign of employers stretching hours. The jumps at the 2020/21 break (civils 46 → 71k, electricians 134 → 101k, QS 38 → 50k) are classification changes, not market events.

### Workforce structure (Census 2021, `census_overlay.csv`)

| Code | Workers (E&W) | Self-employed | 55+ | Young per old | ASHE flags |
|---|---|---|---|---|---|
| 5319 | 233,675 | **73.6%** | 27.1% | 0.53 | ageing; ASHE partial |
| 5323 decorators | 118,005 | **77.8%** | **33.7%** | **0.36** | ageing |
| 5316 carpenters | 215,405 | 66.0% | 22.6% | 0.96 | |
| 5313 bricklayers | 63,160 | 78.1% | 23.7% | 1.14 | (no ASHE median) |
| 5321 plasterers | 64,100 | 83.2% | 16.8% | 1.28 | |
| 5315 plumbers | 159,905 | 51.4% | 21.1% | 1.12 | |
| 5241 electricians | 190,455 | 41.8% | 18.4% | 1.60 | |
| 8159 operatives | 109,240 | 43.4% | 33.1% | 0.43 | ageing; stored shortage |
| 2455 CPMs | 61,180 | 14.0% | 21.1% | 0.54 | |
| 2453 QS | 31,125 | 13.6% | 14.3% | **2.33** | |
| 2121 civils | 59,930 | 19.7% | 19.5% | 1.27 | |

The two trades that rose (5319, decorators) are the **oldest and most self-employed**. Both have about 0.4–0.5 under-30s per 55+ worker. ASHE sees only 15–25% of these workers. QS has the youngest pipeline (2.3 young per old), and its relative pay fell most. That pattern fits a supply (exit) explanation better than a demand one.

### Sponsored visas (repo)
5319 visa rate is 1.4 per 1,000 jobs (2025), carpenters 2.7, bricklayers (SOC 2010) 12.3, civil engineers 3.2 (11.8 in 2021–23). These are low, except for bricklayers. The MAC predicted that SOL listing from August 2023 would be little used because most small builders are not sponsors, and that is what happened. Recruiting from abroad is not what is holding pay down in these trades.

## Causes

### 1. A 2021–23 demand surge in RM&I and new work, now fading [Ext; timing consistent with Repo]
- Private housing RM&I was 18.5% above its February 2020 level in January 2022, and still about 17% above in April 2022 (ONS construction output bulletins: https://www.ons.gov.uk/businessindustryandtrade/constructionindustry/bulletins/constructionoutputingreatbritain/january2022 , https://www.ons.gov.uk/businessindustryandtrade/constructionindustry/bulletins/constructionoutputingreatbritain/april2022). It fell back in late 2022 as interest rates rose. RM&I is general-builder and decorator work (5319 and 5323), which matches where the pay rose.
- Construction vacancies were **65% above** their January–March 2020 level, against +42% for the whole economy (MAC Construction & Hospitality Shortage Review, March 2023: https://www.gov.uk/government/publications/construction-and-hospitality-shortage-review/construction-and-hospitality-shortage-review-accessible).
- Material prices ('All Work') were +24.1% year on year in July 2022 (BEIS/DBT building materials commentary: https://assets.publishing.service.gov.uk/government/uploads/system/uploads/attachment_data/file/1104656/22-cs9_-_Construction_Building_Materials_-_Commentary_August_2022.pdf). Cost volatility raises demand for cost-control and commercial roles. It does not explain QS relative pay falling in the repo data.
- Housebuilding has weakened since: net additional dwellings were 221,410 in 2023–24 and 208,600 (−6%) in 2024–25, 16% below the 2019–20 peak (https://www.gov.uk/government/statistics/housing-supply-net-additional-dwellings-england-2024-to-2025). The 1.5m-homes target is a *future* demand claim. CITB says it needs about 161k more homebuilding workers (https://committees.parliament.uk/writtenevidence/138366/html/). It does not explain pay in 2021–25.
- RICS Construction Monitors show infrastructure as the strongest sector through 2024–25 and **QS as the hardest role to recruit in Q1–Q2 2023** (>50% of respondents) (https://www.rics.org/news-insights/uk-construction-workloads-on-the-rise-labour-finance-material-shortages-creating-issues ; Q2 2025: https://www.rics.org/news-insights/uk-construction-outlook-stable-with-infrastructure-leading-growth-amidst-ongoing-challenges). This **conflicts with the repo data**: ASHE QS relative pay fell. Possible explanations are the 2021 SOC 2020 mapping inflating the QS base (jobs 38 → 50k across the break), IR35-era contractors pricing outside ASHE, and NLW compression. The conflict is unresolved.

### 2. Supply: self-employed exit, EU outflow, ageing [Ext + Repo census]
- Self-employment in construction fell 16.3%, from 914k (Q1 2020) to 765k (Q1 2021), and recovered only to 799k by Q1 2022. Flows from self-employment to employee status drove the fall. Reclassification (same job, new status) peaked at about 80% of such flows in 2020 (ONS, https://www.ons.gov.uk/employmentandlabourmarket/peopleinwork/employmentandemployeetypes/articles/understandingchangesinselfemploymentintheuk/january2019tomarch2022). The MAC (2023) says self-employment "has not recovered" and that the industry wants more direct employment.
- EU-born construction workers: CPA analysis of LFS puts them at 176k (Q3 2019) → 127k (Q3 2020), −28%, and −30% in London (secondary: https://www.mane.co.uk/news/uk-construction-has-lost-a-quarter-of-eu-born-workers-262699). CITB puts the non-UK-born share at 13.4% in 2020, down from a 14.2% peak in 2016 (https://www.citb.co.uk/media/cxxlqsps/citb-migration-and-uk-construction-report-2021.pdf). ONS (2018): 7% of construction workers were EU27 nationals, and about 28% in London (https://www.ons.gov.uk/peoplepopulationandcommunity/populationandmigration/internationalmigration/articles/migrantlabourforcewithintheconstructionindustry/2018-06-19). The MAC (2023) adds that 27% of EEA self-employed worked in construction, equal to about 5% of the construction workforce. The EU exit was concentrated among the **self-employed in London trades**, which is the segment ASHE cannot see. LFS response problems since 2020 make the later figures weak.
- Ageing: per the Census, decorators are 34% aged 55+ and 5319 27%. The apprenticeship pipeline is flat. CITB puts GB construction apprenticeship starts at 29.6k (2016/17), 27.2k (2020/21), 35.4k (2021/22, the peak) and 32.9k (2023/24), with only about half completing (https://www.citb.co.uk/media/tk3dkfn4/citb_apprenticeships-paper-final.pdf; secondary summary of the figures). CITB's Construction Workforce Outlook 2025–29 says about 47,860 extra workers are needed per year, 1.8% of the workforce (https://www.citb.co.uk/about-citb/news-events-and-blogs/citb-publishes-construction-workforce-outlook-2025-29).

### 3. Employment status and composition (IR35, formalisation) [Ext + Repo inference]
- HMRC estimates **280k workers moved from their own personal service company (PSC) payroll to another organisation's payroll** between October 2019 and March 2022. About 120k of those moves were due to the off-payroll (IR35) reform. **Construction accounted for 26,500 movers (8%)**, and 69% of all movers went onto client payrolls (HMRC Feb 2025 update: https://www.gov.uk/government/publications/impacts-of-the-2021-off-payroll-working-rules-reform-in-the-private-and-voluntary-sectors/update-to-the-impacts-of-the-2021-off-payroll-working-rules-reform-in-the-private-and-voluntary-sectors). ASHE is drawn from PAYE records, so these people enter ASHE. PSC contractors are mostly professional and managerial, so 2455's rise from 24 to 43k jobs in 2021–23 and its pay gain fit this mechanism. This is an inference; the HMRC report has no occupation breakdown.
- For 5319, the 2024 headcount step (35 → 43k) and the rising p75 fit experienced general builders moving from self-employed status to employee status. This is an inference, untested at micro level.

### 4. Collective pay rounds at inflation-plus [Ext]
CIJC Working Rule Agreement minimum rates rose 5% (July 2022) and 6% (8% for general operatives) from July 2023, plus 1.5% in January 2024, compounding to 7.59%. The craft rate reached £16.40/hr in July 2026 (https://www.theconstructionindex.co.uk/news/view/cijc-agrees-6-and-8-deals ; https://scaffmag.com/scaffolding-news/cijc-pay-deal-brings-wage-rises-and-extra-holiday-for-construction-workers/). These are trade-press summaries; verify against the CIJC WRA. ONS AWE shows construction regular pay about matching the economy (6.2% vs 6.6% in December 2022 to February 2023: https://www.ons.gov.uk/employmentandlabourmarket/peopleinwork/employmentandemployeetypes/bulletins/averageweeklyearningsingreatbritain/april2023). At *sector* level, the 2021–25 relative gain was modest. The 5319 outlier is occupation-specific.

### 5. Regulation and net zero: real but small for the codes in question [Ext]
- **Building Safety Act 2022:** there is a national shortage of Registered Building Inspectors. The government is putting £70m into up to 700 more inspectors (£55m) and fire engineering (£15m) (https://www.gov.uk/government/news/70m-funding-to-address-building-safety-professional-shortages). These roles code mostly outside the repo's construction codes, for example building inspectors and fire-safety engineers. Building safety managers were raised with the MAC as SOC 1251. ASHE cannot isolate the remediation effect.
- **Retrofit and heat pumps:** MCS-certified heat-pump installs hit a record (about 52k air-source in 11 months of 2024, 88% retrofit). Certified installers rose 2,563 (September 2022) → 5,000 (https://mcscertified.com/2024-is-the-best-year-on-record-for-certified-heat-pump-installations-in-the-uk/). Most of that work goes to plumbers/heating engineers (5315), whose relative pay fell in the repo data. The volume is too small to move a 160k-worker trade. Retrofit coordinators are coded to 5319 per sector submissions to the MAC, and one secondary source says the current 5319 shortage entry covers "retrofitters only". That is a plausible small contributor to 5319's top tail. Unverified.

## What specifically

| Signal | Evidence | Strength |
|---|---|---|
| **General builders / multi-trade building workers (5319)** | Repo: +3.07pp/yr, p75 +5.1pp/yr, jobs +40%. MAC put 5319 on the SOL (2023) | Strongest in repo; part of it is composition |
| **Construction project managers (2455)** | Repo: +1.48pp/yr, jobs 24 → 43k in 2021–23 | Medium; the 2021 base is suspect and IR35 inflow is likely |
| **Painters & decorators (5323)** | Repo: +1.34pp/yr, mostly 2024. Oldest workforce (34% 55+, 0.36 young per old) | Medium; supply exit from ageing; ASHE covers about 22% |
| Carpenters/joiners (5316) | Repo: +0.48 median, p75 +1.63, jobs falling (supply leaving). On the SOL in 2023 | Weak-medium; classic supply-leaving pattern |
| Bricklayers, plasterers, roofers | SOL 2023 and ISL 2024 (bricklayers, roofers, carpenters, stonemasons on the ISL at £30,960 minimum). Repo: bricklayer visa rate 12.3/1,000 (migration substitute); plasterers and roofers relative pay flat or falling 2021–25 | Shortage is claimed, but employee pay shows little (high self-employment, 78–83%) |
| QS, civil engineers, architects | RICS: QS hardest to recruit in 2023. Repo: relative pay falling 2021–25 | Conflict; the repo does not support a QS premium |
| Electricians, plumbers / heat-pump installers | Repo: flat or falling relative pay; jobs down across the break | No revealed premium in employee pay |
| Building safety (inspectors, fire engineers, BSMs) | gov.uk £70m programme; council reports of shortages | Outside repo codes; untested |

**Regions [Repo, CPI quotes, small n of about 10–15 quotes per region and item]:** the London plumber median went £60 (2011) → £90 (2021) → £104 (2025). Northern Ireland went £34 → £85. Other regions were flat at £36–56. Decorator day rates rose most in East Midlands (£120 → £180) and Yorkshire (£126 → £195), and were flat in London-adjacent and Wales quotes. That is consistent with London scarcity, where the EU outflow was largest, but the samples are too thin to lean on. ASHE Table 15 (region × occupation) is not in `data/raw`. It would be the natural next pull.

**Immigration lists [Ext]:** five construction codes, including 5319, were added to the SOL from 7 August 2023 (https://www.freeths.co.uk/insights-events/legal-articles/2023/upcoming-changes-to-the-shortage-occupation-list-construction-sector/). The ISL replaced the SOL from April 2024 (MAC rapid review: https://assets.publishing.service.gov.uk/media/65d5c4252197b2001d7fa725/Rapid_review_of_the_Immigration_Salary_List_2024.pdf). The Temporary Shortage List started on 22 July 2025, and the interim list expires 31 December 2026. The MAC recommended temporary access for 15 construction occupations (https://www.thefis.org/2025/11/20/mac-identifies-key-construction-roles-for-temporary-shortage-list-review/). The occupation-level outcome of the July 2026 Stage 2 report is not verified here. Steel erectors, scaffolders and plant operators were kept off the SOL in 2023: steel erectors because their pay already cleared the threshold, the others because they are RQF 1–2.

## Resolving the trade-price conflict

The claim to resolve: customer hourly rates for electricians (+0.5%/yr), carpenters (+0.8%) and plumbers (+1.1%) rose far slower than UK earnings (+3.5%) over 2011–25, so self-employed trades look weak.

1. **[Repo] The quotes are mostly stale.** Matched outlets (same shop_code and region) in April files:

   | Item | Unchanged 2011→25 | Unchanged 2021→25 | Matched-outlet price change 2021→25 | Unchanged year on year (2021→22, 2022→24, 2024→25) |
   |---|---|---|---|---|
   | Plumber £/hr | 39% | 79% | +2.7% | 90%, 85%, 97% |
   | Electrician £/hr | 32% | 86% | +2.9% | 91%, 90%, 94% |
   | Carpenter £/hr | 30% | 66% | +7.6% | 79%, 81%, 90% |
   | Decorator £/day | 26% | 74% | +6.8% | 88%, 85%, 93% |

   CPI rose about 25% over 2021–25, and ASHE employee pay in these trades rose 17–27%. A third of trade outlets showing the *same* rate after 14 years, through about 50% cumulative inflation, is not credible as transaction pricing. It points to quotes taken from rarely revised list or headline "per hour" rates. The real price moves through call-out fees, minimum charges, job-based quotes, materials mark-up and fewer discounts, none of which the hourly item captures. All of these are shop_type 2 (independents), with base month February, and the price relative within the year is about 1.0. The sample also shrank by a third (for example plumbers 187 → 121 quotes). New outlets enter at higher prices: plumbers new-outlet mean £68.5 against £54.8 for continuing outlets (2011→25). So even the mean-level growth is driven by sample turnover rather than repricing.
2. **[Repo] The movement that exists is at the top.** Plumber p75 went £60 → £72 and p90 £78 → £94, while the median stayed £45 → £50. Electricians' p90 went £80 → £89. The flat median is the sticky round-number mass: 40–45% of plumber quotes are multiples of £5, and about 70% of decorator day rates.
3. **The populations differ.** ASHE covers PAYE employees, including umbrella and agency workers. CIS labour-only subcontractors and sole traders are excluded, and they are 66–83% of the trades in question. The CPI quotes are for *domestic consumer* call-outs from small firms. The 2021–25 employee rise is concentrated in 5319, decorators and CPMs. Plumbers and electricians, the two items with the stalest quotes, showed **no** relative employee-pay rise either. So for those two trades, employee pay and quotes are not in conflict: both show no premium.
4. **Catch-up from a low base and the move to employee status.** In 5319 and decorators, employee pay fell well behind 2011–20 and then recovered. Self-employed people moving to employee status (ONS 2022) plausibly lifted the employee median and p75 by bringing experienced builders onto PAYE. That makes the employee gain partly a change in who is counted, and partly evidence that firms had to pay close to self-employed rates to keep people.
5. **What would settle it.** These are untested here:
   - HMRC Survey of Personal Incomes self-employment profits by SIC (construction is about 22% of self-employment sources). Note the IFS warning about past SPI overcounting: https://ifs.org.uk/news/new-data-show-official-statistics-overcounted-self-employed-decades
   - HMRC CIS deduction/subcontractor statistics.
   - The ONS CPI/CPIH item index for COICOP 04.3.2 (maintenance and repair services). It is built from the same quotes, so it is not independent.
   - The Labour Force Survey self-employed earnings question, for which ONS has published administrative-data comparisons: https://www.ons.gov.uk/peoplepopulationandcommunity/personalandhouseholdfinances/incomeandwealth/articles/measuringselfemploymentincomeusingadministrativedata/taxyearending2016

**Bottom line:** do not read the CPI hourly quotes as evidence of weak demand for self-employed trades. They do not track prices well enough over time. Treat them as uninformative, with a weak hint of rising upper-tail and London rates.

## Caveats
- **SOC break.** 2021–25 results use SOC 2020 codes. ONS found an error in the 2021 ASHE mapping to SOC 2020 and published revised 2021 figures in October 2022 (https://www.ons.gov.uk/employmentandlabourmarket/peopleinwork/earningsandworkinghours/datasets/earningsandhoursworkedallemployeesashetable2). 2021–22 SOC 2020 figures appear to be *mapped* rather than natively coded. The LFS/APS miscoding of January 2021 to September 2022 rated about half of unit groups high-impact. ASHE uses LFS only for major-group weighting, so ONS describes the impact as "negligible" (https://www.ons.gov.uk/employmentandlabourmarket/peopleinwork/employmentandemployeetypes/articles/theimpactofmiscodingofoccupationaldatainofficefornationalstatisticssocialsurveysuk/2022-09-26). The 2455 headcount jump (24 → 43k), the low 2021 2455 pay base, and the civil engineer and QS jumps across the break all look like coding effects. The 2021–22 starting point flatters 2455.
- **2020–21 depression.** The SOC 2020 window starts from 2021–22. In 2021, trades' relative pay was still near the COVID trough (2020 is visibly depressed across all trades). Gains measured from that base are partly recovery.
- **ASHE sees only employees.** This is 15–35% of most trades by Census count. Pay can rise because of who becomes an employee, not because the market price rose. The repo's `ashe_partial=True` flag applies to 5319, 5323, 5316 and the other trades.
- **Small cells.** 5319 has about 300–450 ASHE observations a year, with year-on-year noise of a few per cent. The 2024 step (+8 jobs-k and +5% relative pay) should be confirmed in 2026 ASHE.
- **NLW compression.** Benchmarking against the all-employee median, which the NLW pushed up from 2016 and 2021, mechanically penalises every above-median occupation. Professionals' decline is partly this.
- **External figures.** LFS-based self-employment, nationality and migration figures since 2020 suffer from falling LFS response. Several numbers above come from trade bodies or trade press (CPA, CIJC summaries, CITB secondary summaries, the TSL status) and are flagged as such.
- **Regional CPI.** About 10–15 quotes per region and item: illustrative only.

## Sources
- ONS ASHE Table 14 (raw, `data/raw/ashe14_*`); ONS CPIH L522; ONS CPI price quotes (`data/raw/cpi_quotes`); Census 2021 occupation by status/age; Home Office visa grants (all via the repo).
- ONS, Understanding changes in self-employment in the UK, January 2019 to March 2022: https://www.ons.gov.uk/employmentandlabourmarket/peopleinwork/employmentandemployeetypes/articles/understandingchangesinselfemploymentintheuk/january2019tomarch2022
- ONS, Impact of miscoding of occupational data: https://www.ons.gov.uk/employmentandlabourmarket/peopleinwork/employmentandemployeetypes/articles/theimpactofmiscodingofoccupationaldatainofficefornationalstatisticssocialsurveysuk/2022-09-26
- ONS ASHE Table 2 (2021 SOC 2020 mapping correction note): https://www.ons.gov.uk/employmentandlabourmarket/peopleinwork/earningsandworkinghours/datasets/earningsandhoursworkedallemployeesashetable2
- ONS, Migrant labour force within the construction industry (2018): https://www.ons.gov.uk/peoplepopulationandcommunity/populationandmigration/internationalmigration/articles/migrantlabourforcewithintheconstructionindustry/2018-06-19
- ONS construction output, January 2022 and April 2022: https://www.ons.gov.uk/businessindustryandtrade/constructionindustry/bulletins/constructionoutputingreatbritain/january2022 ; https://www.ons.gov.uk/businessindustryandtrade/constructionindustry/bulletins/constructionoutputingreatbritain/april2022
- ONS AWE, April 2023: https://www.ons.gov.uk/employmentandlabourmarket/peopleinwork/employmentandemployeetypes/bulletins/averageweeklyearningsingreatbritain/april2023
- MAC, Construction and hospitality shortage review (March 2023): https://www.gov.uk/government/publications/construction-and-hospitality-shortage-review/construction-and-hospitality-shortage-review-accessible
- MAC, Rapid review of the Immigration Salary List (February 2024): https://assets.publishing.service.gov.uk/media/65d5c4252197b2001d7fa725/Rapid_review_of_the_Immigration_Salary_List_2024.pdf
- HMRC, Update to the impacts of the 2021 off-payroll working rules reform (February 2025): https://www.gov.uk/government/publications/impacts-of-the-2021-off-payroll-working-rules-reform-in-the-private-and-voluntary-sectors/update-to-the-impacts-of-the-2021-off-payroll-working-rules-reform-in-the-private-and-voluntary-sectors
- MHCLG, Housing supply: net additional dwellings 2024–25: https://www.gov.uk/government/statistics/housing-supply-net-additional-dwellings-england-2024-to-2025
- BEIS/DBT, Building materials commentary (August 2022): https://assets.publishing.service.gov.uk/government/uploads/system/uploads/attachment_data/file/1104656/22-cs9_-_Construction_Building_Materials_-_Commentary_August_2022.pdf
- gov.uk, £70m for building safety professional shortages: https://www.gov.uk/government/news/70m-funding-to-address-building-safety-professional-shortages
- CITB, Construction Workforce Outlook 2025–29: https://www.citb.co.uk/about-citb/news-events-and-blogs/citb-publishes-construction-workforce-outlook-2025-29 ; Migration and UK construction 2021: https://www.citb.co.uk/media/cxxlqsps/citb-migration-and-uk-construction-report-2021.pdf ; apprenticeships paper: https://www.citb.co.uk/media/tk3dkfn4/citb_apprenticeships-paper-final.pdf ; written evidence HLV009: https://committees.parliament.uk/writtenevidence/138366/html/
- RICS UK Construction Monitor Q1 2023: https://www.rics.org/news-insights/uk-construction-workloads-on-the-rise-labour-finance-material-shortages-creating-issues ; Q2 2025: https://www.rics.org/news-insights/uk-construction-outlook-stable-with-infrastructure-leading-growth-amidst-ongoing-challenges
- MCS, 2024 record heat pump installs: https://mcscertified.com/2024-is-the-best-year-on-record-for-certified-heat-pump-installations-in-the-uk/
- IFS, self-employment overcount in SPI: https://ifs.org.uk/news/new-data-show-official-statistics-overcounted-self-employed-decades
- ONS, Measuring self-employment income using administrative data: https://www.ons.gov.uk/peoplepopulationandcommunity/personalandhouseholdfinances/incomeandwealth/articles/measuringselfemploymentincomeusingadministrativedata/taxyearending2016
- Secondary and trade press (verify before citing): CPA EU-born figures via https://www.mane.co.uk/news/uk-construction-has-lost-a-quarter-of-eu-born-workers-262699 ; CIJC deals https://www.theconstructionindex.co.uk/news/view/cijc-agrees-6-and-8-deals , https://scaffmag.com/scaffolding-news/cijc-pay-deal-brings-wage-rises-and-extra-holiday-for-construction-workers/ ; SOL 2023 https://www.freeths.co.uk/insights-events/legal-articles/2023/upcoming-changes-to-the-shortage-occupation-list-construction-sector/ ; TSL https://www.thefis.org/2025/11/20/mac-identifies-key-construction-roles-for-temporary-shortage-list-review/
