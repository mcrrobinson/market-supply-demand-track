# Market Supply & Demand Tracker

## Research question

> Which UK occupations have seen real (inflation-adjusted) hourly pay rise or fall over the last ~10–15 years, and what does that say about where demand is outrunning supply?

**Idea:** what employers actually pay shows scarcity better than what anyone says about it. If pay for an occupation rises faster than inflation, demand is outrunning supply. If it lags inflation, the occupation is oversupplied. This only works over time: one snapshot of pay levels also reflects training costs, risk and overheads.

## Signal used

### Wage / hourly rate vs. inflation

People misreport their own jobs in surveys and forecasts. What employers pay is harder to fudge, so that's the signal.

- **Earnings:** ONS ASHE (Annual Survey of Hours and Earnings), Table 14: median gross hourly pay excluding overtime, by 4-digit SOC occupation, yearly. ASHE comes from employer payroll returns.
- **Inflation:** ONS CPIH annual index, used to deflate nominal pay to a fixed base year.
- **Metric:** compound annual real-pay growth per occupation. ASHE also reports headcount (number of jobs), which lets us split occupations into:
  - pay up, headcount up → demand growing
  - pay up, headcount down → supply leaving
  - pay down, headcount up → oversupply / easy entry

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
  - **long, 2011–12 → 2024–25 (main ranking):** only occupations that can be compared straight across the 2021 SOC change (70 occupations).
  - **soc2010, 2011–12 → 2018–19:** all SOC 2010 occupations (~270). 2020 is skipped because of COVID/furlough distortion.
  - **soc2020, 2021–22 → 2024–25:** all SOC 2020 occupations (~295). Too short and post-COVID, so treat it as indicative only.
- **Continuity test (long window):** ONS publishes no bridge across the 2021 code change. An occupation is carried across only if it has the same code *and* name in 2019 and 2021, and nothing jumps at the break: headcount stays within 0.75–1.33× and pay relative to all employees within ±10% (2018–19 vs 2021–22). 75 of 261 shared codes pass; see `output/continuity_check.csv` for each occupation's result and reason. Notable exclusions: software developers (SOC 2020 restructured IT occupations) and nurses (split into specialisms). Retail cashiers also fail, because COVID moved their 2021 headcount, so the test is a bit strict.
- **Two-year averaged endpoints:** each year is deflated first, then averaged. A single year at each end turned sampling noise into fake ±9%/yr "trends".
- **Precision filter:** an occupation stays in only if ONS rates its median "reasonably precise" (CV ≤ 10%) in *every* endpoint year, and it has ≥10k jobs.
- **Benchmark:** growth is measured relative to all employees, so economy-wide real-wage shifts don't drown the signal.
- **Minimum-wage flag (†):** marks occupations whose starting median was within 25% of the adult minimum wage. The NLW rose much faster than median pay, so their "outperformance" is largely policy, not scarcity.

## First findings

### Long window, 2011–12 → 2024–25 (70 continuous occupations)

All employees: +0.72% real pay per year.

- **Top:** low-paid service work (elementary admin, retail, hairdressers, cooks), but 6 of the top 15 are minimum-wage-flagged. The unflagged leaders are chefs, food process operatives, cleaning supervisors, vehicle sales and fork-lift drivers, a pattern of hospitality and logistics tightening.
- **Bottom:** a mix of public-sector pay restraint (police, fire, physiotherapists, occupational therapists, SEN teachers, medical secretaries) and technician and science roles (QA, electrical, IT support technicians, chemical scientists). Most grew in headcount while pay lagged, i.e. "oversupply / easy entry", or pay set by policy for public-sector roles.
- **Spot figures (real pay growth relative to all employees, per year):**
  - LGV drivers: +0.32 pp, jobs +2.5%/yr, so demand growing
  - Hairdressers and barbers (employees): +1.18 pp, but minimum-wage driven
  - Electricians: −0.79 pp, jobs −1.2%/yr. These are employees only; many electricians are self-employed, so ASHE likely understates them.
  - Accountants: −1.06 pp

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
- `analysis/real_pay.py`: load → deflate → rank → chart
- `output/`: results CSVs and charts
