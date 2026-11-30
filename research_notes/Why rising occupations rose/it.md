# Why IT / software occupations rose

Scope: IT and software occupations in ONS ASHE Table 14. That is SOC 2010 2133–2139 and 3131–3132, and SOC 2020 1137, 2131–2139 and 3131–3133. Written 2026-11-02.

Two kinds of evidence are kept apart throughout. **[repo]** marks numbers computed here from `output/*.csv` or the raw ASHE files in `data/raw/ashe14_<year>/` (Table 14.6a: hourly pay excluding overtime, deflated by April CPIH to 2025 £; 14.9a: hours). **[ext]** marks a claim from an outside source, with its URL.

Scratch scripts (outside the repo): `/tmp/claude-1000/-home-matt-market-supply-demand-track/982c5a36-b1b8-4752-86ad-a9ac457d62d8/scratchpad/it/{yby,agg,rates}.py`.

## Summary

1. **IT is a quantity winner, not a price winner.** [repo] The 3-digit group 213 (IT professionals) had real median hourly pay of £28.97 in 2011 and £29.04 in 2025, flat in real terms for 14 years (+0.04%/yr against +0.72%/yr for all employees). Over the same period its jobs went from 537k to 1,051k, and total paid hours grew 2.1–2.2 pp/yr faster than the all-employee figure in both SOC windows. Pay beats the all-employee benchmark only for a few sub-roles, and only in some years.
2. **The all-employee benchmark flatters low-paid jobs.** [repo] The National Living Wage lifted the all-employee median and p10. Against other professionals (group 2), IT does beat the field: IT professionals ran about +0.4 to +0.5 pp/yr ahead of group 2 over 2011–25, and about +1.4 pp/yr ahead in 2021–25. The fair reading is that IT held its real pay while other graduate professions lost theirs.
3. **The real price winners are few and narrow.**
   - SOC 2010 2135, IT business analysts, architects and systems designers: +0.91 pp/yr in 2011–19. Steady drift up 2011–17, then a 2018 spike.
   - SOC 2020 2134, programmers: +1.05 pp/yr in 2021–25, concentrated in a single step from 2022 to 2023.
   - SOC 2020 1137, IT directors: +3.78 pp/yr in 2021–25. Almost all of this is a 2021 base-year anomaly. Drop 2021 and the figure is −0.07 pp/yr.
4. **Growth since 2021 is at the top of the distribution.** [repo] For programmers (2134), real pay changed as follows from 2021 to 2025: p10 −2.4%, p25 +1.5%, median +5.7%, p75 +11%, p90 about +16%. The spread widened, consistent with demand tilting towards experienced staff and fewer junior hires. Support and operations technicians (3131/3132) lost real pay relative to the average at every percentile.
5. **No visible AI hit on pay yet, but the hiring stalled.** [repo] From 2023 to 2025, group 213 jobs were flat (1,051k to 1,051k, against +4.5% for all employees), and programmers' median, p75 and p10 all grew slightly slower than the all-employee equivalents. The losses are in technicians and residual roles: 3132 −8k jobs, 3131 −16k, 2139 n.e.c. −24k. Testers lost relative pay (−8 pp in 2024 alone). [ext] Job-ad and firm-level studies (KCL 2025) find junior postings falling at AI-exposed firms. That fits the widening percentile spread, but it does not prove AI caused it.

## Data findings [repo]

### 1. Repo headline metrics (as computed by `analysis/real_pay.py`)

Columns: real = real median growth (%/yr); rel = real pay growth vs all employees (pp/yr); rel p75 = the same at the 75th percentile; hours rel = total paid hours vs all employees (pp/yr); visa = sponsored work visa grants per 1,000 jobs.

**SOC 2010 window, 2011–12 to 2018–19**

| Code | Occupation | Real %/yr | Rel (pp/yr) | Rel p75 | Hours rel | Visa per 1k (2021–23) | Quadrant |
|---|---|---|---|---|---|---|---|
| 2135 | IT business analysts, architects, systems designers | 1.36 | **+0.91** | +1.04 | +1.87 | 24.2 | demand growing |
| 2136 | Programmers & software dev | 0.44 | −0.01 | +0.47 | **+4.97** | 25.5 | oversupply (migration substitute) |
| 3131 | IT operations technicians | −0.07 | −0.52 | −0.13 | +1.60 | 1.0 | oversupply |
| 2133 | IT specialist managers | −0.12 | −0.57 | −0.51 | −0.60 | 1.7 | demand falling |
| 2134 | IT project & programme managers | −0.53 | −0.98 | n/a | −0.33 | 31.6 | demand falling (migration substitute) |
| 3132 | IT user support technicians | −0.68 | −1.14 | −0.96 | +2.08 | 1.2 | oversupply |
| 2139 | IT & telecoms professionals n.e.c. | −0.69 | −1.15 | −1.74 | +1.26 | 8.4 | oversupply |
| 2137 | Web design & development | −0.79 | −1.24 | −1.42 | +4.85 | 12.4 | oversupply (migration substitute) |

**SOC 2020 window, 2021–22 to 2024–25**

| Code | Occupation | Real %/yr | Rel (pp/yr) | Rel p75 | Hours rel | Visa per 1k (2025) | Quadrant |
|---|---|---|---|---|---|---|---|
| 1137 | IT directors | 4.79 | **+3.78** | +3.63 | +6.12 | 2.9 | demand growing |
| 2134 | Programmers & software dev | 2.06 | **+1.05** | +2.93 | +4.06 | 6.5 | demand growing |
| 3131 | IT operations technicians | 1.70 | +0.69 | +0.24 | −4.86 | 0.7 | supply leaving |
| 2139 | IT professionals n.e.c. | 1.04 | +0.03 | +0.89 | −13.38 | 2.9 | supply leaving |
| 2137 | IT network professionals | 0.62 | −0.38 | n/a | −1.45 | 1.5 | demand falling |
| 2133 | IT business analysts, architects, systems designers | −0.04 | −1.04 | +1.67 | +7.63 | 5.9 | oversupply |
| 3133 | Database admins & web content technicians | −0.10 | −1.10 | n/a | +13.66 | 0.5 | oversupply |
| 3132 | IT user support technicians | −0.23 | −1.23 | −0.23 | −2.97 | 0.5 | demand falling |
| 2132 | IT managers | −0.70 | −1.71 | −0.98 | −1.28 | 1.2 | demand falling |
| 2131 | IT project managers | −0.95 | −1.95 | −0.48 | +1.44 | 4.7 | oversupply |
| 2136 | IT quality & testing | −1.85 | −2.86 | n/a | +13.31 | 9.8 | oversupply |

Notes on coverage:
- 2135 cyber security (SOC 2020) is not in the outputs, because its 2021 median CV is 12%, above the 10% filter.
- The long window (2011–25) contains only 3132 user support technicians: −0.93%/yr real, −1.65 pp/yr relative, hours +2.22 pp/yr. Every other IT code fails the SOC 2010 to SOC 2020 continuity test, because SOC 2020 restructured IT.

### 2. Aggregates: the field as a whole (3-digit rows of Table 14.6a)

CAGR from two-year endpoint averages. Real %/yr, with the gap to all employees in brackets.

| Group | Metric | 2011–19 | 2021–25 | 2011–25 | 2022–25 (excl. 2021) |
|---|---|---|---|---|---|
| 213 IT professionals | median | 0.00 (−0.46) | 0.90 (−0.10) | 0.04 (−0.69) | 2.35 (+0.22) |
| 213 | p75 | −0.05 (−0.20) | 1.57 (**+1.24**) | 0.17 (−0.05) | 2.71 (+1.11) |
| 213 | p90 | −0.36 (−0.53) | 1.98 (**+1.23**) | −0.04 (−0.12) | 3.07 (+0.76) |
| 213 | p25 | −0.30 (−1.18) | 0.43 (−1.59) | −0.19 (−1.56) | 1.99 (−1.12) |
| 213 | total paid hours | 3.49 (**+2.18**) | 3.30 (**+2.06**) | 5.08 (+3.86, inflated by the SOC break) | 1.16 (−0.29) |
| 313 IT technicians | median | −0.46 (−0.92) | 0.32 (−0.68) | −0.78 (−1.51) | 1.73 (−0.39) |
| 313 | total paid hours | 3.17 (+1.87) | −0.57 (−1.81) | 2.69 (+1.47) | −1.28 (−2.73) |
| 2 All professionals | median | −0.38 (−0.83) | −0.50 (−1.50) | −0.45 (−1.17) | 1.08 (−1.05) |
| All employees | median | 0.46 | 1.00 | 0.72 | 2.13 |

Levels in 2025 £/hour:

| Group | 2011 | 2019 | 2021 | 2023 | 2025 |
|---|---|---|---|---|---|
| 213 median | 28.97 | 28.72 | 28.68 | 27.59 | 29.04 |
| 213 p90 | 49.29 | 46.75 | 46.34 | 46.18 | 49.23 |
| 313 median | 20.56 | 19.63 | 18.38 | 17.50 | 18.49 |
| All-employee median | 16.34 | 16.92 | 17.54 | 17.12 | 17.90 |
| 213 jobs (k) | 537 | 728 | 910 | 1,051 | 1,051 |
| 313 jobs (k) | 202 | 264 | 304 | 310 | 289 |

The 213 jump from 728k to 910k jobs between 2019 and 2021 sits mostly at the SOC 2010 to SOC 2020 break: it is reclassification, not hiring. The rise from 910k to 1,051k between 2021 and 2023 is real hiring, the post-COVID tech boom.

Reading the aggregates:
- Within IT professionals, real pay was flat at the median and below it, and grew only at p75 and p90 after 2021.
- The quantity of IT work grew about 2 pp/yr faster than all employees until 2023, then stopped.
- IT technicians (313) lost both real pay and, since 2021, volume.

### 3. Year by year: when it happened

**Median relative to the all-employee median** (ratio):

| Year | 2135 / 2133 analysts | 2136 / 2134 programmers | 2133 / 2132 IT managers | 1136 / 1137 IT directors | 3132 support | 3131 ops | 2136 testers (SOC 2020) |
|---|---|---|---|---|---|---|---|
| 2011 | 1.77 | 1.66 | 1.95 | 2.84 | 1.26 | 1.26 | – |
| 2015 | 1.82 | 1.70 | 1.99 | 2.73 | 1.22 | 1.22 | – |
| 2017 | 1.85 | 1.67 | 1.96 | 2.80 | 1.16 | 1.17 | – |
| 2018 | **1.93** | 1.70 | 1.88 | 2.93 | 1.17 | 1.18 | – |
| 2019 | 1.86 | 1.67 | 1.85 | 2.74 | 1.14 | 1.20 | – |
| *SOC break* | | | | | | | |
| 2021 | 1.78 | 1.57 | 1.73 | 2.09 | 1.05 | 1.02 | 1.45 |
| 2022 | 1.73 | 1.59 | 1.69 | **2.53** | 1.04 | 0.99 | 1.40 |
| 2023 | 1.72 | **1.64** | 1.68 | 2.63 | 1.03 | 1.01 | 1.38 |
| 2024 | 1.65 | 1.64 | 1.64 | 2.48 | 1.00 | 1.03 | 1.28 |
| 2025 | 1.75 | 1.63 | 1.62 | 2.67 | 1.02 | 1.02 | 1.34 |

The IT directors column uses SOC 2010 1136 (IT & telecoms directors, about 30–35k jobs) up to 2020, and SOC 2020 1137 (IT directors, 45–72k jobs) from 2021. The levels across the break are not comparable. Real median: £46.34 in 2011, £46.39 in 2019, £36.68 in 2021, £43.13 in 2022, £47.82 in 2025. The two definitions differ, so the drop at 2021 is a reclassification.

**Programmers, SOC 2020 2134, real 2025 £/hour:**

| Year | p10 | p25 | Median | p75 | Jobs (k) | Mean paid hours |
|---|---|---|---|---|---|---|
| 2021 | 16.94 | 21.22 | 27.55 | 34.96 | 337 | – |
| 2022 | 15.68 | 20.70 | 27.20 | 34.92 | 368 | – |
| 2023 | 16.43 | 21.00 | 28.13 | 37.54 | 420 | – |
| 2024 | 17.03 | 21.46 | 29.08 | 38.14 | 398 | – |
| 2025 | 16.54 | 21.54 | 29.13 | 38.82 | 423 | – |
| All employees, 2021 to 2025 | 11.26 to 12.44 | 12.91 to 13.73 | 17.54 to 17.90 | 26.07 to 26.07 | | |

p90 relative to the all-employee p90: 1.19 (2021), 1.23, 1.35, 1.31, 1.36 (2025).

Year-on-year real median growth minus the all-employee figure, in pp. Bold marks the spike years.

- **SOC 2010 2135 analysts/architects:** +1.5 (2012), 0.0, +0.3, +1.3, +1.1, +0.7, **+4.5 (2018)**, −4.2 (2019). The 2011–17 drift is real but small, about +0.7 pp/yr. The 2018–19 endpoint sits on the 2018 spike, which inflates the +0.91 headline. The 2011–17 drift alone gives roughly +0.6 pp/yr.
- **SOC 2020 1137 IT directors:** **+20.3 (2022)**, +4.1, −6.0, **+7.8 (2025)**. In 2021, the row shows 72k jobs and 31.0 mean paid hours. In 2022 it shows 45k jobs and 36.5 hours. A 37% drop in headcount alongside an 18% jump in hours in a single year is a coding or sample artefact, not a labour market event. On a 2022–23 to 2024–25 window, the median is −0.07 pp/yr relative and p75 is +2.47 pp/yr, with the p75 gain driven by 2025 alone (£57.00 to £63.70).
- **SOC 2020 2134 programmers:** +1.5 (2022), **+3.0 (2023)**, −0.3 (2024), −0.7 (2025). The whole relative gain arrives in April 2023, at the tail of the 2021–22 boom. After that it stalls.
- **SOC 2020 2136 testers:** −3.1, −1.1, **−8.1 (2024)**, +4.7. Jobs doubled from 12k to 24k (CV 6–9%, noisy).
- **SOC 2020 2135 cyber security:** real median 30.96 (2021, CV 12%), 26.17, 24.16, 27.19, 28.70 (2025). Jobs 14k, 20k, 27k, 35k, 32k. A fast-expanding, junior-heavy entry cohort first pulled the median down, then it recovered as the cohort aged. Too noisy to rank.

**Quantity, jobs (k), SOC 2020:**

| Code | 2021 | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|
| 2134 programmers | 337 | 368 | 420 | 398 | 423 |
| 2133 analysts/architects | 149 | 154 | 173 | 198 | 193 |
| 1137 IT directors | 72 | 45 | 47 | 61 | 71 |
| 2139 IT n.e.c. | 94 | 115 | 95 | 73 | 71 |
| 3131 IT operations technicians | 87 | 92 | 95 | 78 | 79 |
| 3132 IT user support technicians | 184 | 177 | 174 | 178 | 166 |
| 3133 database admins | 32 | 27 | 42 | 44 | 45 |
| 2136 testers | 12 | 19 | 21 | 22 | 24 |
| 2135 cyber security | 14 | 20 | 27 | 35 | 32 |

SOC 2010, 2011 to 2019: programmers 2136 went from 150k to 252k (+68%) while their relative pay was flat (1.66 to 1.67). Web design 2137 went from 31k to 51k while its real median fell (£22.45 to £20.67).

### 4. Census 2021 overlay (`output/census_overlay.csv`)

| Code | Census workers | Self-employed share | Share 55+ | Young per old |
|---|---|---|---|---|
| 1137 IT directors | 112k (ASHE: 45–72k) | **32%** | 21% | 0.17 |
| 2139 IT n.e.c. | 80k | **29%** | 19% | 0.75 |
| 2134 programmers | 264k | 9% | 9% | **3.1** |
| 2136 testers | 18k | 6% | 9% | 2.3 |
| 3132 support | 104k | 2% | 12% | 2.5 |
| 3133 database admins | 45k | 12% | 10% | 3.0 |

The median occupation has 8.6% self-employed and a young-per-old ratio of 0.96. Two readings:
- Programmers, database admins and support technicians have very young workforces, so the supply pipeline is abundant.
- IT directors and IT n.e.c. are heavily self-employed. These are largely contractors running a personal service company (PSC), who describe themselves as "director". That is the IR35 margin.

## Causes

### A. Demand for experienced software, architecture and data staff (strong evidence)
- [repo] Total paid hours for IT professionals grew about +2.1 pp/yr faster than all employees in both 2011–19 and 2021–23. That is too long a run to be a single shock.
- [repo] Relative pay rose only where the work is senior or design-level (2135 / 2133 analysts and architects; programmers at p75 and p90). It fell for routine, scriptable or supportable work: web design, testing, support and operations.
- [ext] The MAC's 2019 full Shortage Occupation List review put programmers and software developers (2136) at the top of its shortage indicators and recommended putting the whole occupation on the list. Its 2023 review recommended full coverage for 2135 and 2136 again. https://www.gov.uk/government/publications/full-review-of-the-shortage-occupation-list-may-2019 ; https://www.gov.uk/government/publications/review-of-the-shortage-occupation-list-2023 ; secondary summary: https://techcrunch.com/2019/05/29/review-of-uk-migration-rules-calls-for-more-dev-jobs-to-be-fast-tracked
- The 2021–22 boom (remote work, cloud migration, fintech and VC funding) is the standard explanation for the jump from 910k to 1,051k jobs in 2021–23. Rate rises and funding cuts are the standard explanation for the stall in 2023. I did not source these drivers individually. Treat them as context, not evidence.

### B. Elastic supply held relative pay flat: migration, graduates and career changers (strong evidence)
- [repo] SOC 2010 programmers, web designers and IT project managers are flagged `migration_substitute`. Their visa rates in 2021–23 were 25.5, 12.4 and 31.6 grants per 1,000 jobs, against a threshold of 10. Analysts and architects (2135) were also high at 24.2.
- [repo] By 2025 (SOC 2020), visa rates for these roles had fallen to 5–10 per 1,000. This followed the April 2024 rise in salary thresholds and the July 2025 change that limited sponsorship to RQF 6 (degree-level) roles. The repo treats the two snapshots as cross-sections, not a trend.
- [repo] A young-per-old ratio of 3.1 for programmers means a large entry pipeline.
- Programmers in 2011–19 are the clearest case of demand met by supply: +68% headcount at a flat relative wage.
- [ext] BCS reports that UK 18-year-olds entering computing degrees fell 9% in 2025. This suggests the pipeline is now shrinking, though it will not show in ASHE for years. (Secondary report: https://www.theregister.com/2025/10/16/uk_tech_grad_jobs/)

### C. IR35 / off-payroll reforms move contractors into PAYE (moderate evidence, mostly compositional)
- [ext] HMRC (updated 27 Feb 2025) estimates the April 2021 private-sector reform affected about 120,000 workers. Information & communication was the sector with the largest fall in PSC employments (about −50,000, −33%). 79,500 workers in that sector changed payroll between October 2019 and March 2022, and 96% of all moves were to becoming an employee of an organisation other than the worker's own PSC. https://www.gov.uk/government/publications/impacts-of-the-2021-off-payroll-working-rules-reform-in-the-private-and-voluntary-sectors/update-to-the-impacts-of-the-2021-off-payroll-working-rules-reform-in-the-private-and-voluntary-sectors
- [repo] The timing is consistent: group 213 added +141k jobs in 2021–23, and IT p75 and p90 moved ahead of the all-employee figure after 2021. Former contractors are experienced and well paid, and folding them into the employee count lifts the upper percentiles.
- [repo] The census shows 32% of IT directors self-employed and 112k census IT directors against 45–72k in ASHE. A PSC director who pays themselves a small PAYE salary appears in ASHE with low hourly pay. The odd 2021 row for 1137 (72k jobs, 31 hours) could be the last cohort of these contractor-directors, but that is a hypothesis.
- The public-sector reform in April 2017 comes just before the 2018 spike for analysts and architects (2135). That fits, but it is not identified: ASHE Table 14 has no sector split.

### D. Offshoring and automation of routine IT (moderate evidence)
- [repo] Support (3132), operations (3131) and web design (2137) lost relative pay throughout.
- Since 2021, technicians (313) have also lost volume: hours −1.8 pp/yr relative to all employees. IT n.e.c. fell from 115k to 71k jobs.
- Testing doubled in headcount while its relative pay fell. Low-barrier QA entry, and probably offshore and automated competition, are plausible explanations. I found no UK revealed-data source that isolates offshoring.

### E. AI from 2023 (weak but consistent)
- [repo] Not visible in pay levels. Programmers' median, p10 and p75 grew slightly slower than the all-employee figures in 2023–25. The all-employee p10 was pushed up by the NLW. Hiring of IT professionals stopped (213 jobs flat in 2023–25), and residual roles shrank. The widening spread in 2021–25 (p90 up, p10 down) is consistent with fewer juniors.
- [ext] A KCL study (Klein Teeselink, Oct 2025) used job postings and LinkedIn profiles for 2021–25. At highly LLM-exposed firms, employment fell 4.5% and junior positions fell 5.8%. Average pay at those firms rose by more than £1,300, but through seniority mix, not higher pay for the same role. Advertised salaries for exposed occupations fell 6.3%. Software engineers and data analysts were among the steepest drops in postings. This matches the repo pattern: in a flat or shrinking headcount with fewer juniors, the median rises through composition. https://www.kcl.ac.uk/news/new-study-reveals-early-impact-of-ai-on-job-market-in-uk
- [ext] An FT analysis, cited by the Intergenerational Foundation, found graduate software development postings in June 2025 down 65% on June 2019. Graduate postings also fell in less AI-exposed fields such as HR and engineering, so macro weakness is a competing explanation. https://if.org.uk/2025/08/26/will-ai-take-your-graduate-job/
- [ext] ONS vacancies in information & communication were about 33k in Aug–Oct 2025, down 13.5% (reported in a parliamentary answer). https://parallelparliament.co.uk/question/96018/vacancies ; ONS series: https://www.ons.gov.uk/employmentandlabourmarket/peopleinwork/employmentandemployeetypes/datasets/vacanciesbyindustryvacs02

## What specifically is rising

Ranked by strength of the revealed signal:

1. **Design and architecture roles** (SOC 2010 2135, SOC 2020 2133 analysts, architects, systems designers):
   - 2011–19: the only IT code with a durable median gain over the all-employee figure, about +0.6 to +0.9 pp/yr, with high visa use.
   - 2021–25: the median is −1.04 pp/yr relative, dragged down by a 2021 base of £31.18, and jobs grew from 149k to 198k. But p75 is +1.67 pp/yr relative and 2025 jumped +6 pp. The pay sits at the senior end.
2. **Senior and upper-percentile software developers** (SOC 2020 2134, p75 and p90): relative p75 +2.93 pp/yr. Because the p25 relative gap fell over the same years (1.64 to 1.57), this is a seniority or skill premium, not an occupation-wide rise.
3. **IT directors at the top end** (1137, p75 2025): a single-year spike. The median gain is a base-year artefact.
4. **Cyber security** (SOC 2020 2135): fastest headcount growth (14k to 35k). Pay is too noisy to call. The recovery after 2023 fits an expanding cohort gaining seniority.

ASHE cannot rank specific skills (cloud, data or ML, security, specific languages). The only public sources by skill are job-ad aggregators (for example IT Jobs Watch, which publishes advertised permanent salaries and contractor day rates), and those are stated, not revealed, prices. I did not use them. HMRC's IR35 data gives sector-level PSC flows, not skills.

## Contrast cases (losers within the field)

| Code | Window | Real pay | Volume | Reading |
|---|---|---|---|---|
| 3132 user support | 2011–25 | −0.93%/yr; −1.65 pp/yr relative; p75 −1.23 | hours +2.2 pp/yr (2011–19); jobs 184k to 166k in 2021–25 | Easy entry and a young pipeline (young-per-old 2.5). Visa use about 1 per 1,000, so supply is domestic. Pay compressed towards the NLW-lifted median: 1.26× in 2011, 1.02× in 2025. |
| 3131 IT operations | 2021–25 | +0.69 pp/yr, but on shrinking supply | jobs 95k to 79k in 2023–25 | Supply leaving: automation and managed services. Pay holds, quantity falls. |
| 2137 web design (SOC 2010) | 2011–19 | −1.24 pp/yr | +4.85 pp/yr hours | Templating and platforms lowered the skill barrier; jobs grew 31k to 51k. |
| 2136 testers (SOC 2020) | 2021–25 | −2.86 pp/yr | +13 pp/yr hours (12k to 24k) | Low-barrier entry into a growing activity. |
| 2132 IT managers / 2131 IT project managers | 2021–25 | −1.7 / −1.95 pp/yr | flat | Generalist management of IT: no premium. |

The common thread: in IT, pay rose only where the work is hard to codify and requires experience. Roles that are easy to enter, offshore or automate had volume growth at falling relative pay.

## Caveats

- **SOC 2020 restructured IT.** New unit groups were created for IT directors (1137), cyber (2135) and testing (2136). Programmers' code moved from 2136 to 2134, and SOC 2010 2133 split into 2131 and 2132. There is no ONS bridge, so 2011–19 and 2021–25 are separate experiments. The 213 jobs jump from 2019 to 2021 is mostly reclassification. https://www.ons.gov.uk/methodology/classificationsandstandards/standardoccupationalclassificationsoc/soc2020
- **2021 is fragile.** ONS corrected an error in mapping ASHE 2021 to SOC 2020; the revised 2021 tables used here came out in the 2022 release. Separately, the LFS SOC 2020 miscoding (January 2021 to September 2022) feeds ASHE weighting at major-group level; ONS calls the impact "minimal". The 1137 row for 2021 still looks anomalous, so treat any 2021–25 figure that starts from 2021 with suspicion and use the 2022-based comparisons above. https://www.ons.gov.uk/employmentandlabourmarket/peopleinwork/employmentandemployeetypes/articles/theimpactofmiscodingofoccupationaldatainofficefornationalstatisticssocialsurveysuk/2022-09-26
- **Sampling.** ASHE is a 1% sample of PAYE jobs. CVs for small codes (cyber, testers, 1137, SOC 2010 2134) run 5–12%, so single-year moves of ±5 pp are within noise. The repo's two-year endpoints dampen this, but they do not remove spikes that sit inside an endpoint (2135 in 2018, 1137 in 2021).
- **The benchmark.** Relative growth is measured against all employees, whose median and p10 were pushed up by the NLW. Every high-paid occupation looks worse on this benchmark, so a comparison with group 2 (professionals) is fairer for IT.
- **Composition.** Rising medians at flat headcount can come from fewer juniors, or from IR35 bringing contractors onto payroll, without anyone's pay rising. ASHE Table 14 has no age, tenure or sector split. Table 20 (occupation by age) or the ASHE microdata (SRS) would separate these effects.
- **ASHE excludes the self-employed.** Contractor and PSC day rates, the margin where IT scarcity is classically priced, are invisible here. IR35 moves people across that boundary.
- **Visa snapshots.** Rule changes in 2024 and 2025 dominate the gap between the 2021–23 and 2025 figures, so they are not a trend.

## Sources

ONS and repo:
- ONS ASHE Table 14 (all years): https://www.ons.gov.uk/employmentandlabourmarket/peopleinwork/earningsandworkinghours/datasets/occupation4digitsoc2010ashetable14
- ONS SOC 2020: https://www.ons.gov.uk/methodology/classificationsandstandards/standardoccupationalclassificationsoc/soc2020
- ONS, impact of occupational miscoding (2022): https://www.ons.gov.uk/employmentandlabourmarket/peopleinwork/employmentandemployeetypes/articles/theimpactofmiscodingofoccupationaldatainofficefornationalstatisticssocialsurveysuk/2022-09-26
- ONS vacancies by industry (VACS02): https://www.ons.gov.uk/employmentandlabourmarket/peopleinwork/employmentandemployeetypes/datasets/vacanciesbyindustryvacs02

Government and MAC:
- HMRC, Update to the impacts of the 2021 off-payroll working reform (Feb 2025): https://www.gov.uk/government/publications/impacts-of-the-2021-off-payroll-working-rules-reform-in-the-private-and-voluntary-sectors/update-to-the-impacts-of-the-2021-off-payroll-working-rules-reform-in-the-private-and-voluntary-sectors
- MAC, Full review of the SOL (2019): https://www.gov.uk/government/publications/full-review-of-the-shortage-occupation-list-may-2019
- MAC, Review of the SOL (2023): https://www.gov.uk/government/publications/review-of-the-shortage-occupation-list-2023
- MAC, SOL 2020 report: https://assets.publishing.service.gov.uk/government/uploads/system/uploads/attachment_data/file/927352/SOL_2020_Report_Final.pdf

Research and secondary:
- KCL, Klein Teeselink (Oct 2025), early AI impact on the UK job market: https://www.kcl.ac.uk/news/new-study-reveals-early-impact-of-ai-on-job-market-in-uk
- Intergenerational Foundation (Aug 2025), citing FT and ISE: https://if.org.uk/2025/08/26/will-ai-take-your-graduate-job/
- The Register (Oct 2025), ISE and BCS figures on tech graduate hiring and computing entrants (secondary): https://www.theregister.com/2025/10/16/uk_tech_grad_jobs/
- Parliamentary answer on ONS vacancies by industry, 2025: https://parallelparliament.co.uk/question/96018/vacancies
