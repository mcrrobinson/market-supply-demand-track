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

### Shorter windows

- **Low pay rose fastest, and policy drove most of it.** In 2011–19 most of the top 15 were minimum-wage-flagged (bar staff, waiters, cleaners, retail). Leave those out and the strongest unflagged signals are mostly "supply leaving": pay up, headcount down (chemical process operatives, skilled trades n.e.c., postal workers, assemblers).
- **Professional public-sector and education roles lagged most:** special needs teachers, librarians, careers advisers, and in 2021–25 mental health and specialist nurses, head teachers and HE lecturers. Headcount mostly *grew* while real pay fell. That points to pay set by policy, not to oversupply. This signal is weak wherever the state is the main employer.
- **2021–25 is short and post-COVID**, and it includes the 2022 inflation spike. Treat it as indicative only.
- **The `data.md` check:** employed hairdressers and barbers have a 2025 median of about **£12.33/hr**, far below the £60/hr in `data.md`. That gap is the utilisation and gross-takings problem in action (and most barbers are self-employed, so ASHE misses them).

## Run

```
uv sync
uv run python analysis/real_pay.py
```

Writes `output/real_pay_<window>.csv` (long, soc2010, soc2020), `ranking_*.png`, `quadrants_*.png` and `continuity_check.csv`.

## Layout

- `data/raw/`: ONS downloads (not committed; see `data/SOURCES.md`)
- `analysis/real_pay.py`: load (pay, percentiles, hours, overtime) → deflate → rank → chart
- `output/`: results CSVs and charts
