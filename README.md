# Market Supply & Demand Tracker

## Research question

> Which UK occupations have seen real (inflation-adjusted) hourly pay rise or fall over the last ~10–15 years, and what does that say about where demand is outrunning supply?

**Idea:** what employers actually pay shows scarcity better than what anyone says about it. If pay for an occupation rises faster than inflation, demand is outrunning supply. If it lags inflation, the occupation is oversupplied. This only works over time: one snapshot of pay levels also reflects training costs, risk and overheads.

## Signal used

### Wage / hourly rate vs. inflation

People misreport their own jobs in surveys and forecasts. What employers pay is harder to fudge, so that's the signal.

- **Earnings:** ONS ASHE (Annual Survey of Hours and Earnings), Table 14: median gross hourly pay excluding overtime, by 4-digit SOC occupation, yearly. ASHE comes from employer payroll returns.
- **Inflation:** ONS CPIH annual index, used to deflate nominal pay to a fixed base year.
- **Metric:** compound annual real-pay growth per occupation relative to all employees. Paired with growth in total paid hours (jobs × mean paid hours, also from ASHE), it splits occupations into:
  - pay up, hours up → demand growing
  - pay up, hours down → supply leaving
  - pay down, hours up → oversupply / easy entry
  - pay down, hours down → demand falling
- **Companion signals from ASHE:** mean paid overtime for full-timers (employers stretching existing staff), and 75th-percentile pay (for occupations pinned near the minimum wage).
- **Customer prices for labour-intensive services (ONS CPI price quotes):** the CPI basket records hourly rates for plumbers, electricians, carpenters, cleaners, childminders and solicitors, plus haircuts, manicures, car servicing and more. We compare them with ASHE employee pay in the same trade. This is the only signal here that reaches the self-employed.
- **Sponsored work visas (Home Office):** Skilled Worker and Health and Care Worker grants per 1,000 employee jobs. Sponsoring costs employers a licence, a Certificate of Sponsorship and the Immigration Skills Charge (~£1,000 per worker per year), so it is costly, revealed evidence that domestic hiring at the going wage failed.

Pay growth alone is *not* a shortage detector. The Migration Advisory Committee found it barely correlates with employer-reported hard-to-fill vacancies (see `reports/`). It measures scarcity the market resolved through price. Scarcity held down by policy pay-setting, monopsony or migration needs other signals (hours, overtime, visas, agency premia).

## Signals not used

### Occupational forecasts
This is analysis of now, not the future.

### Employer surveys and interviews
Can be biased. Subjective.

### Vacancy data / job posts
Unreliable (ghost jobs, reposts) and inconsistent between sectors.

## Maybe

### Recruiters in fields
Lots of recruiters in a field suggests money and demand there. But recruiter presence is partly cultural. Very online fields (e.g. software) get plenty of recruiters, while an oil refinery job probably has little online presence even though the demand is clearly there. This would skew the results.

## Caveats

- **SOC code break:** ASHE moved from SOC 2010 to SOC 2020 in 2021, so occupation codes aren't directly comparable across the break. We need a crosswalk or two separate windows (2011–2020 and 2021–now).
- **Self-employed missing:** ASHE only covers employees. Barbers, hairdressers renting chairs, and freelance or contract developers mostly aren't in it.
- **Gross vs. net:** a haircut price is the shop's takings, before chair rent, products and VAT. A contractor's day rate has to cover holidays, pension and gaps between contracts. Compare like with like.
- **Utilisation:** price × throughput estimates (see `data.md`) assume 100% booked time, which is never true.
- **Small samples:** some 4-digit occupations have small ASHE samples, and ONS flags those estimates as unreliable. Filter on the coefficient of variation (CV).

## Self-employed sanity check

`data.md` holds rough price × throughput estimates for self-employed work that ASHE misses. They're a sanity check, not part of the main analysis.

## Method details

- **Windows:**
  - **long, 2011–12 → 2024–25 (main ranking):** only occupations that can be compared straight across the 2021 SOC change (69 occupations, 66 ranked).
  - **soc2010, 2011–12 → 2018–19:** all SOC 2010 occupations (~270). 2020 is skipped because of COVID/furlough distortion.
  - **soc2020, 2021–22 → 2024–25:** all SOC 2020 occupations (~295). Too short and post-COVID, so treat it as indicative only.
- **Continuity test (long window):** ONS publishes no bridge across the 2021 code change. An occupation is carried across only if it has the same code *and* name in 2019 and 2021, and nothing jumps at the break: headcount stays within 0.75–1.33× and pay relative to all employees within ±10% (2018–19 vs 2021–22). 73 of 261 shared codes pass; see `output/continuity_check.csv` for each occupation's result and reason. Notable exclusions: software developers (SOC 2020 restructured IT occupations) and nurses (split into specialisms). Retail cashiers also fail, because COVID moved their 2021 headcount, so the test is a bit strict.
- **Two-year averaged endpoints:** each year is deflated first, then averaged. A single year at each end turned sampling noise into fake ±9%/yr "trends".
- **Precision filter:** an occupation stays in only if ONS rates its median "reasonably precise" (CV ≤ 10%) in *every* endpoint year, and it has ≥10k jobs.
- **Benchmark:** growth is measured relative to all employees, so economy-wide real-wage shifts don't drown the signal.
- **Minimum-wage flag (†):** marks occupations whose starting median was within 25% of the adult minimum wage. The NLW rose much faster than median pay, so their median "outperformance" is largely policy, not scarcity. Two cases:
  - **† p75:** the occupation's 75th percentile ends ≥ £2 above the minimum wage (in 2025 £), clear of the NLW spillover zone found by Low Pay Commission research. It is ranked on 75th-percentile growth against the all-employee 75th percentile.
  - **policy-bound:** even the 75th percentile is within £2 of the floor, so the whole pay distribution is pinned and pay cannot reveal scarcity. These are left out of the ranking (still in the CSV). In the long window that's hairdressers and barbers, beauticians, and retail assistants.
- **Total paid hours:** jobs × mean paid hours per week (ASHE 14.9a), relative to all employees. It replaces headcount as the quantity axis because it also catches part-timers working more. Headcount growth is the fallback where hours are missing.
- **Visa intensity (`analysis/visas.py`):** the Home Office only publishes reliable 4-digit codes in two frames, so there are two snapshots, each read as a cross-section, not a trend:
  - **2021–23 average, SOC 2010 codes** (the post-Brexit peak), per 1,000 ASHE 2019 jobs. Used for the soc2010 and long windows.
  - **2025, SOC 2020 codes** (after the 2024–25 tightening; the care worker route closed to new overseas recruitment in July 2025), per 1,000 ASHE 2025 jobs. Used for the soc2020 and long windows.

  Only Skilled Worker and Health and Care Worker routes count. Seasonal Worker grants (quota-set, mostly farm and horticulture) are reported separately as `seasonal_rate_*`. Religious, creative, exchange and intra-company routes are excluded. Counts are entry clearance only, so in-country switches (large for care workers) are missing.

  **Migration standing in for pay** (`migration_substitute`): ≥10 grants per 1,000 jobs a year (1% of the employee workforce recruited from abroad annually) while pay lags the market or is policy-bound.
- **Overtime:** mean paid overtime hours per week for full-time employees (ASHE 14.11a). We use the mean, not the median, because the median appears to cover only people who do overtime. Many cells are suppressed, so coverage is partial (25 of 69 long-window occupations), and unpaid overtime (teachers, doctors) is invisible.

## First findings

### Long window, 2011–12 → 2024–25 (69 continuous occupations, 66 ranked)

All employees: +0.72% real pay per year at the median, +0.22% at the 75th percentile.

- **Top:** hospitality, food and logistics. Elementary admin, cooks and agricultural workers are ranked on 75th-percentile pay. They're followed by chefs, food process operatives, cleaning supervisors, vehicle sales and fork-lift drivers.
- **Most of the top is "supply leaving": pay up, hours down.** Only 4 occupations are "demand growing" (e.g. chefs, LGV drivers, cleaning supervisors).
- **Pay and hours move in opposite directions:** the correlation across occupations is −0.42 in the long window (about −0.15 in the shorter ones). If demand shifts dominated, they would move together. This suggests supply-side change (workers leaving or entering) drove most relative pay change over the period. Caveat: if the lowest-paid workers are the ones leaving, the median rises mechanically (a composition effect).
- **Bottom:** public-sector pay restraint (police, fire, physiotherapists, OTs, SEN teachers, medical secretaries) and technician and science roles (QA, electrical, IT support technicians, chemical scientists).
- **Overtime shows where pay is held down:** full-time paid overtime fell almost everywhere (all employees: 1.1 → 0.7 h/week). Among the 25 occupations with data, it rose clearly only for **fire officers (+0.45 h/week)**; police (now 1.3 h/week above the average) and two construction occupations rose a negligible +0.05. That is the predicted pattern: where pay can't move, adjustment shows up in hours.
- **Spot figures (pay vs all employees per year, total hours vs all employees per year, FT overtime):**

  | Occupation | Pay | Total hours | Overtime |
  |---|---|---|---|
  | LGV drivers | +0.32 pp | +1.16 pp | 4.3 h/week (3.6 above average), so demand growing |
  | Electricians (employees only; many are self-employed) | −0.79 pp | −2.61 pp | 2.1 h/week |
  | Police | −1.70 pp | +0.13 pp | 2.1 h/week |
  | Hairdressers and barbers | policy-bound | −3.2 pp | — |

### What customers pay vs what employees earn (`analysis/service_prices.py`)

April CPI price quotes matched to ASHE occupations, 2011–12 → 2024–25 (UK earnings: +3.5%/yr nominal):

- **Trades got relatively cheaper, on paper. This is mostly a data artefact.** Customer hourly rates for electricians (+0.5%/yr), carpenters (+0.8%), plumbers (+1.1%) and decorators' day rates (+1.1%) grew far slower than UK earnings. But 79–86% of plumber and electrician quotes in matched outlets were exactly unchanged from 2021 to 2025 (CPI +25%), and a third were unchanged since 2011, so these are rarely revised headline rates, not what trades actually charge. Where quotes move, it is at the top and in London (London plumber median £60 → £104, small sample). Don't read this as a demand signal (see `reports/Why rising occupations rose.md`).
  - Caveat: these are collector-recorded list rates, often rounded and sticky (plumber £50/hr for years), and real jobs are often priced per job, not per hour.
- **Only driving lessons beat earnings** (+4.2%/yr; driving instructors are almost all self-employed, so ASHE has no wage for them). Childminders and car servicing roughly kept pace.
- **Hair and beauty prices lagged employee wages.** Men's cuts rose +2.8%/yr (median +3.6%), women's cut and blow-dry +3.0% and manicures +2.0%. Meanwhile minimum-wage-driven employee pay in salons rose +4.2–4.7%. Salon margins were squeezed between rising wage floors and prices customers wouldn't pay. That is a plausible driver of the documented shift from employed stylists to self-employed chair-renters.
- **2021–22 → 2024–25:** wages jumped with the inflation shock (+6.5–10%/yr in these trades) while customer prices rose only 0.6–7%. Prices were stickier than pay almost everywhere.

**The barber question** (`output/barber_band.csv`): the mean April 2025 men's haircut is **£20.53**, matching the `data.md` estimate. Self-employed hourly earnings = price × cuts per hour × share of hours with a client − chair rent (£4/hr assumed):

| Men's cut, £20.53 | 50% busy | 65% busy | 80% busy |
|---|---|---|---|
| 2 cuts/hr | £16.53 | £22.69 | £28.85 |
| 3 cuts/hr | £26.80 | £36.04 | £45.28 |

So a self-employed barber nets roughly **1.3–3.7× the £12.33 employee median**, and about 2.4× in a middle case. The `data.md` £60/hr is the 3-cuts, 100%-busy ceiling, before rent. Utilisation and chair rent are unpublished assumptions, so read this as a range.

### Sponsored migration vs pay

- **2021–23 (the visa peak):** 21 of 270 SOC 2010 occupations recruited ≥10 per 1,000 jobs from abroad while their pay lagged the market. The NHS group stands out: medical practitioners (29 per 1,000 jobs, pay −1.3 pp/yr), nurses (24, −0.8), radiographers (34, −1.8) and vets (24, −1.3). The other big group is professional services and IT: accountants, management consultants, finance analysts, IT project managers and programmers. This is the pattern the research predicted: where employers could hire abroad, they didn't have to raise pay.
- **Care workers are the exception that proves the caveat:** senior care workers (146 per 1,000 jobs) and care workers (50) recruited the most heavily of all, but their pay *beat* the market. That pay growth was minimum-wage-driven, and the counts miss in-country switches, so the visa signal and the pay signal are both distorted for care.
- **2025:** after the 2024–25 rule changes, skilled-route grants fell from ~140k a year to ~45k, and only 2 occupations are flagged (researchers and social science professionals). So the visa channel's capacity to stand in for pay has largely been switched off. If those shortages are real, the next few years of ASHE should show pay or hours responding.
- **Long window:** accountants, chemical scientists and social science professionals are flagged in both snapshots.

### Public sector: shortage in quantities, not pay (`analysis/public_sector.py`)

Nurses and teachers sit at the bottom of the pay ranking, with headcount growing, so the quadrant chart calls them "oversupply". Administrative counts of what people actually did say the opposite:

- **Teacher training missed target almost every year.** Secondary recruitment averaged 82% of the DfE target in 2015/16–2018/19 and 61% in 2021/22–2024/25, bottoming at 48% in 2023/24. Physics averaged 21%. Primary stayed near or above 100%. The 2025/26 rebound (secondary 89%, physics 78%) mostly comes from targets being cut (the physics target halved, 2,820 → 1,410), not from more recruits.
- **Teacher vacancies rose more than fivefold.** Advertised vacancies went from 0.1% of teachers in 2010/11 to 0.6% in 2023/24, and eased to 0.35% by 2025/26. Leaver rates were 9–10.6% a year before COVID, 8.5% in 2024/25.
- **Nursing grew on imports.** Internationally trained nurses were 48–49% of new NMC registrants in FY2021/22–2023/24, against 29% in 2020/21. As visa rules tightened the share fell to 26% in 2025/26, while total joiners dropped from 60k to 42k. UK-trained net growth was only 1.6k–8.3k a year on a register of ~850k.

`output/public_sector_flags.csv` relabels an occupation **pay-suppressed** when its pay lags the market and one of these quantity tests shows strain: ITT recruitment below target on average over the window; nurses at ≥10 visas per 1,000 jobs (2021–23); or internationally trained nurses ≥25% of new registrants. Results:

- **Relabelled:** nurses (both frames), all seven SOC 2020 nursing groups, and secondary teachers (both frames).
- **Kept as they were:** primary teachers (recruitment met target) and SOC 2010 midwives (7.6 visas per 1,000 jobs).

So in these occupations, falling relative pay with rising headcount is pay restraint covered by imports and unfilled training places, not a surplus of workers. Caveats: the DfE data is England only, the NMC data is UK-wide and covers nurses, midwives and nursing associates together, and NMC flows only start in 2020.

### Census 2021: who ASHE can't see, and who is about to retire (`analysis/census.py`)

The 2021 Census recorded the occupation, age and employment status of every worker in England and Wales (4-digit SOC 2020). Across all workers, 16.8% were self-employed and 21.5% were aged 55+, roughly one under-30 per worker aged 55+.

- **ASHE is blind to much of the skilled trades.** Self-employed shares are taxi drivers 92%, shopkeepers 84%, driving instructors 84%, farmers 83%, decorators 78%, building trades n.e.c. 74%, gardeners 68%, carpenters 66%, beauticians 64%, hairdressers and barbers 59%, plumbers 51% and electricians 42%. For these trades the employee pay trend covers at most 58% of the workforce, and usually a minority. The CPI customer price (attached as `cpi_price_vs_earnings_long`) reaches the self-employed, but trade quotes are often stale (see above). Self-employed share itself has no relationship with pay growth (Spearman 0.00).
- **Older workforces saw only slightly faster pay growth:** Spearman 0.16 between the 55+ share and relative pay 2021–25, and 0.20 over 2011–25. So far the market has priced in little of the retirement wave.
- **Driving instructors are the clearest age-driven shortage.** They are 42% aged 55+ with about 6 under-30s per 100 older instructors, 84% self-employed (no ASHE estimate), and driving lessons were the only CPI service whose price beat earnings (+0.6 pp a year). Old workforce, no pipeline, and the price is responding.
- **Stored shortage** (`stored_shortage`): 55+ share at least 1.25× the all-worker average while pay has not beaten the market. Managers are left out, because they are older by career stage. The largest are HGV drivers (36% aged 55+, 0.19 young per old; pay beat the market over 2011–25 but lagged after the 2021 spike), metalworking fitters, HE lecturers, postal workers, construction operatives, local government admin, community nurses and medical secretaries. Pay hasn't responded, so a retirement-driven shortage is likely ahead for these occupations rather than already resolved.
- **Oldest workforces:** farmers (55% aged 55+), care escorts (55%), caretakers (47%), clergy (46%), houseparents (46%), undertakers (44%), driving instructors (42%) and psychotherapists (42%).

Caveats: this is a single 2021 snapshot, taken during furlough. It covers England and Wales, not the UK. "Self-employed" is a person's main job only, so it misses side jobs.

### Why the "winners" rose (`reports/Why rising occupations rose.md`)

Ten investigations covered every occupation that beat the market, checking the year-by-year series, pay relative to the minimum wage, and composition and code changes. **Very few show employers bidding up pay for scarce workers:**

- **Genuine and priced:**
  - vets in 2021–25 (EU graduates down from 1,314 to 325 a year; customer prices rose faster still)
  - HGV drivers (a 2013–16 drift plus a 2021–22 spike that has since faded)
  - crane drivers
  - electrical and production engineers in 2011–19
  - senior developers since 2021, at the top of the pay distribution only
  - finance analysts in 2024–25, which looks cyclical
- **Scarce, but the price is capped:** childminders (Ofsted register down 57%, customer price falling relative to the minimum wage), nurses and teachers.
- **Bargaining:** train drivers, rail assistants and bus drivers, each restoring ground lost during pay freezes. The rail "crew shortage" was mostly withheld rest-day working.
- **Not scarcity:**
  - **Minimum-wage floor:** most mid-low paid winners held a flat multiple of the minimum wage.
  - **Recovery from 2020–21.**
  - **Composition:** low-paid jobs disappearing.
  - **Coding artefacts:** the 2021 SOC change, the ONS mapping error, the functional-managers catch-all.
  - **IR35:** moved contractors onto payrolls.

Two method fixes follow. First, compare each occupation with its own starting position in the pay distribution, not with the all-employee median. The NLW rose 37% against the median's 27% in 2021–25, which flatters low-paid jobs and penalises well-paid ones. Second, don't use 2021 as a base year.

### Why pay overall hasn't beaten inflation (`analysis/wages_inflation.py`)

**Inflation didn't eat a normal pay rise. Since 2008 the economy has barely produced more per hour, so there was little real pay rise to eat.** Real pay per hour can be split exactly into output per hour × labour share × (GDP deflator / CPIH) × (cash pay / total compensation). ONS national accounts, log points per year:

| | 2000–08 | 2008–19 | 2019–25 | 2008–25 |
|---|---|---|---|---|
| Nominal pay per hour | 4.20 | 1.89 | 4.33 | 2.75 |
| CPIH | 2.01 | 2.03 | 4.12 | 2.77 |
| **Real pay per hour** | **2.19** | **−0.14** | **0.21** | **−0.02** |
| = output per hour | 1.48 | 0.47 | 0.37 | 0.43 |
| + labour share | 0.55 | −0.11 | 0.10 | −0.03 |
| + consumer vs producer prices | 0.48 | −0.33 | −0.05 | −0.23 |
| + cash share of pay costs | −0.31 | −0.17 | −0.21 | −0.19 |
| Real AWE, weekly (check) | 2.10 | −0.09 | 0.92 | 0.27 |

- **Productivity is the main cause.** Output per hour grew 2.2%/yr in 1971–2007 and 0.43%/yr in 2008–25. By 2025 it was 39% below the old trend. Real pay can't grow faster than output per hour for long unless workers take a bigger share, and they haven't.
- **Profits didn't take a bigger cut.** The labour share was 57.9% in 2008 and 57.6% in 2025. It dipped to 55.9% in 2023, when prices rose before pay, and has since recovered.
- **Wage-setting kept pace with prices.** Since 2019 nominal pay rose 4.3%/yr, double the 2008–19 rate. Real AWE fell only in 2022 (−1.6%) and has grown every year since. The feeling that inflation eats rises is the 2008–19 pattern: pay rose about 2%/yr and so did prices.
- **Two smaller leaks.** Each takes about 0.2 pp/yr.
  - **Prices:** what workers buy got dearer than what the UK produces. Sterling fell in 2008–09, VAT rose in 2011, and imported energy jumped in 2022.
  - **Employer pay costs:** more of each pound of pay cost went on employer pensions (auto-enrolment, 2012–19) and NICs (April 2025). Cash pay fell from 83.7% to 81.2% of what employers spend on pay.
- **Median pay did a bit better than the average.** ASHE median hourly pay grew 0.65 pp/yr in 2011–25 against AWE's 0.58, because the minimum wage compressed the bottom of the distribution.
- **Not explained by an investment collapse in volume terms.** Real business investment grew about 2%/yr after 2008, similar to 2000–08. Why productivity stalled is not tested here.

### Shorter windows

- **Low pay rose fastest, and policy drove most of it.** In 2011–19 most of the top 15 were minimum-wage-flagged (bar staff, waiters, cleaners, retail). Leave those out and the strongest unflagged signals are mostly "supply leaving": pay up, headcount down (chemical process operatives, skilled trades n.e.c., postal workers, assemblers).
- **Professional public-sector and education roles lagged most:** special needs teachers, librarians, careers advisers, and in 2021–25 mental health and specialist nurses, head teachers and HE lecturers. Headcount mostly *grew* while real pay fell. That points to pay set by policy, not to oversupply. This signal is weak wherever the state is the main employer (see the public-sector section above).
- **2021–25 is short and post-COVID**, and it includes the 2022 inflation spike. Treat it as indicative only.
- **The `data.md` check:** employed hairdressers and barbers have a 2025 median of about **£12.33/hr**, far below the £60/hr in `data.md`. That gap is the utilisation and gross-takings problem in action (and most barbers are self-employed, so ASHE misses them).

## Run

```
uv sync
uv run python analysis/real_pay.py
uv run python analysis/service_prices.py
uv run python analysis/public_sector.py
uv run python analysis/census.py
uv run python analysis/wages_inflation.py
```

Writes `output/real_pay_<window>.csv` (long, soc2010, soc2020), `ranking_*.png`, `quadrants_*.png`, `visas_*.png` and `continuity_check.csv`, plus `service_prices*`, `barber_band.csv` and `public_sector_{panel,flags}.csv` / `public_sector.png`, `census_overlay.csv` / `census_age_pay.png`, and `wages_decomposition.csv` / `wages_index.csv` / `wages_inflation.png`.

## Layout

- `data/raw/`: ONS downloads (not committed; see `data/SOURCES.md`)
- `analysis/real_pay.py`: load (pay, percentiles, hours, overtime) → deflate → rank → chart
- `analysis/visas.py`: Home Office sponsored visa grants by 4-digit occupation (cached to `data/processed/`)
- `analysis/service_prices.py`: CPI service price quotes vs ASHE pay in the same trade, plus the barber band (run after `real_pay.py`)
- `analysis/public_sector.py`: DfE teacher training, vacancy and leaver data and NMC register flows; relabels lagging-pay public-sector occupations as pay-suppressed (run after `real_pay.py`)
- `analysis/census.py`: Census 2021 self-employed share and age profile by occupation, joined to ASHE pay and CPI prices (run after `service_prices.py`)
- `analysis/wages_inflation.py`: splits all-employee real pay growth into productivity, labour share, price wedge and non-cash pay costs (ONS national accounts)
- `output/`: results CSVs and charts
