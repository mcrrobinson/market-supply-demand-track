# Finance, legal and business professionals: why some rose and others fell

Scope: the finance, legal, HR and business-services codes that came out as "real pay and total paid hours beat the UK average" in `output/real_pay_*.csv`. That covers SOC 2010 2419 and 3542 for 2011–19, SOC 2020 2422, 3571 and 3533 for 2021–25, and 1139 over the long window. It also covers the business professions that did *not* rise.
Data: ONS ASHE Table 14.6a (median and percentile hourly pay excluding overtime), 14.6b (CV), 14.7a (annual gross pay), 14.9a (hours). Pay is shown relative to the all-employee median. The year-by-year series were rebuilt with the repo's own `_read_table` loader (scratch script, not in the repo).
"Repo data" means numbers computed from ASHE here. "External" means a claim made by a named source. Recruiter and law-firm salary announcements are **stated** pay, not revealed pay, and are flagged where used.

---

## Summary

- **Most of the headline "risers" are classification artefacts, not scarcity.**
  - *2419 legal professionals n.e.c.* is a different occupation in each SOC basis. Under SOC 2010 it held generic "lawyer / legal counsel" titles, with a median about 3.0× all employees. In SOC 2020, "lawyers" moved to 2412 and paralegals, conveyancers and legal executives moved *in*. The median fell to about 1.0× (continuity check: pay ratio 0.37 at the break).
  - The 2011–19 rise (+0.54) and the 2021–25 fall (−3.64) are therefore about two different populations. The fall is mostly dilution by fast-growing lower-paid paralegal-type jobs (jobs 56k→87k, mean/median 1.40→1.66).
- **Functional managers n.e.c. (1139) is a catch-all for vague senior titles, and its gain is all in 2022–25.**
  - The SOC 2020 coding index sends bare "Director", "Manager", "Manager, operations", "Head of strategy", "Head of legal", "Head of internal audit", "Chief of staff" and "Director, programme/project" titles there.
  - It does **not** hold compliance, risk, ESG or data managers. Those code to 2482, 2431/2440, 2152 and 2135.
  - Relative pay was flat for a decade (about 2.0× in 2011–21; the 2011–19 window gives −0.01 pp/yr). It then rose to 2.24× in 2025 while ASHE jobs went 89k→157k in two years. That pattern points to composition or coding, not a price signal.
- **The one finance riser with a credible demand story is finance & investment analysts/advisers (SOC 2020 2422): +2.30 pp/yr, p75 +3.81.**
  - The gain is concentrated in 2024–25 and at the top of the distribution (p90/all-p90 rose from 1.16 to 1.28, 2023→25).
  - It also shows in annual pay including bonuses (+1.85 pp/yr), so it is not a bonus-to-salary shift.
  - The timing fits the high-rate, record-profit period for UK banks (2023–24), but this was the same occupation (as SOC 2010 3534) that *lagged* by −1.31 pp/yr in 2011–19. It is cyclical, not a structural shortage.
- **HR officers (3571, +1.20) and financial & accounting technicians (3533, +1.04) are modest, recent and partly rebounds.**
  - HR officers fell steadily relative to all employees in 2011–20 (1.18→1.05×) and only climbed back above 1.0× in 2025.
  - 3533 is small (33–43k jobs) with CV up to 9.9%, and its coding index includes "Financial controller". Treat it as low confidence.
- **Several business professions fell: accountants, solicitors, taxation experts, management consultants.**
  - Accountants: −1.50 pp/yr in 2011–19, −1.19 in 2021–25; relative pay 1.67× in 2011 to 1.44× in 2025.
  - Solicitors: SOC 2010 2413 −1.01, then SOC 2020 2412 −2.09 with p75 −3.74.
  - Taxation experts: −3.51 (a 2024 step on a noisy series).
  - Management consultants: −1.72 in 2011–19, −0.42 in 2021–25.
  - Professional supply is expanding: solicitors with practising certificates +3%/yr, admissions +15% in 2024; accountancy body membership +2.5%/yr. The SOC 2010 groups also had heavy visa use (17–26 sponsored grants per 1,000 jobs in 2021–23). The regulation-driven expansion in compliance (2482: jobs/hours +9.4%/yr) came with *falling* relative pay (−1.77). Demand growth met elastic supply.

---

## Data findings (repo data)

### 1. Window results from `output/real_pay_*.csv`

`headline_rel` = real median pay growth minus all-employee growth (pp/yr). `hours_rel` = total paid hours vs all employees (%/yr). Visa = sponsored grants per 1,000 ASHE jobs per year.

**2011→2019 (SOC 2010)**

| Code | Occupation | Jobs k 11/12→18/19 | headline_rel | p75 rel | hours_rel | Quadrant | Visa 21–23 |
|---|---|---|---|---|---|---|---|
| 2419 | Legal professionals n.e.c. | 35.5→46.5 | **+0.54** | – | +2.17 | demand growing | 7.8 |
| 3542 | Business sales executives | 227.5→250 | **+0.38** | +0.49 | +0.52 | demand growing | 2.1 |
| 1139 | Functional managers n.e.c. | 59.5→67 | −0.01 | – | −0.06 | demand falling | 2.4 |
| 2424 | Business & financial project mgmt | 192→259.5 | −0.18 | −0.28 | +3.20 | oversupply | 3.5 |
| 1131 | Financial managers & directors | 243.5→322 | −0.21 | −0.20 | +2.75 | oversupply | 1.8 |
| 3535 | Taxation experts | 17.5→16.5 | −0.39 | – | −1.81 | demand falling | **17.0** |
| 3537 | Financial & accounting technicians | 35.5→32.5 | −0.60 | – | −3.10 | demand falling | 3.9 |
| 3562 | HR & IR officers | 118.5→155 | −1.00 | −0.83 | +2.76 | oversupply | 1.5 |
| 2413 | Solicitors | 80→83 | −1.01 | +0.08 | −0.99 | demand falling | 5.4 |
| 2425 | Actuaries, economists, statisticians | 16.5→29 | −1.07 | – | **+7.08** | oversupply | 12.7 |
| 3534 | Finance & investment analysts | 99.5→127.5 | −1.31 | −1.62 | +2.62 | oversupply | **16.5** |
| 2421 | Chartered & certified accountants | 80.5→88.5 | −1.50 | −1.37 | −0.24 | demand falling | **25.7** |
| 3538 | Financial accounts managers | 110→113.5 | −1.55 | −1.65 | −0.86 | demand falling | 1.8 |
| 2423 | Management consultants & bus. analysts | 133.5→191.5 | −1.72 | −1.39 | +3.95 | oversupply | **17.3** |

**2021→2025 (SOC 2020)**

| Code | Occupation | Jobs k 21/22→24/25 | headline_rel | p75 rel | hours_rel | Quadrant | Visa 25 |
|---|---|---|---|---|---|---|---|
| 1139 | Functional managers n.e.c. | 79→135.5 | **+2.38** | +3.47 | **+17.80** | demand growing | 1.5 |
| 2422 | Finance & investment analysts/advisers | 178.5→217 | **+2.30** | **+3.81** | +5.34 | demand growing | **11.5** |
| 3549 | Business assoc. profs n.e.c. | 75→110.5 | +1.84 | +0.68 | +12.95 | demand growing | 1.0 |
| 3571 | HR & IR officers | 143.5→166.5 | **+1.20** | +1.36 | +4.10 | demand growing | 0.8 |
| 3533 | Financial & accounting technicians | 35→36.5 | **+1.04** | – | +0.87 | demand growing | 1.5 |
| 3534 | Financial accounts managers | 137.5→141.5 | +0.44 | +0.71 | +0.50 | demand growing | 1.3 |
| 2431 | Management consultants & bus. analysts | 227.5→265 | −0.42 | +0.55 | +4.26 | oversupply | 6.6 |
| 1131 | Financial managers & directors | 430→444 | −0.58 | +0.64 | −1.02 | demand falling | 1.3 |
| 2421 | Chartered & certified accountants | 107.5→87 | −1.19 | +0.49 | **−8.40** | demand falling | 4.5 |
| 3552 | Business sales executives | 182.5→181.5 | −1.27 | −0.97 | −1.90 | demand falling | – |
| 2433 | Actuaries, economists, statisticians | 31.5→50.5 | −1.35 | – | +15.24 | oversupply | 6.3 |
| 2482 | QA & regulatory profs (incl. compliance) | 108→146.5 | −1.77 | −1.52 | +9.41 | oversupply | 1.7 |
| 2412 | Solicitors and lawyers | 134.5→138 | −2.09 | **−3.74** | −0.20 | demand falling | 3.1 |
| 2423 | Taxation experts | 29.5→31 | **−3.51** | – | +0.18 | oversupply | 5.4 |
| 2419 | Legal professionals n.e.c. | 60→79.5 | **−3.64** | – | +8.71 | oversupply | 3.3 |

Long window (2011–25, continuous codes only): 1139 gives +0.58 pp/yr pay, hours +5.26. 2421 accountants gives −1.06 pay, −0.80 hours, and is flagged `migration_substitute`. 2422 ranks 21st of 294 SOC 2020 occupations on 2021–25 pay.

### 2. Year by year: median relative to the all-employee median (14.6a)

| Year | 1139 FM n.e.c. | 1131 Fin mgrs | 2419 Legal n.e.c.† | 2413/2412 Solicitors† | 2421 Accountants | 3534→2422 Fin analysts† | 3562→3571 HR off.† | 3535→2423 Tax† | 3542 Bus. sales |
|---|---|---|---|---|---|---|---|---|---|
| 2011 | 2.01 | 2.47 | 2.84 | 1.91 | 1.67 | 1.62 | 1.18 | 2.02 | 1.09 |
| 2013 | 2.05 | 2.46 | 2.97 | 1.83 | 1.67 | 1.59 | 1.17 | 1.92 | 1.13 |
| 2015 | 2.07 | 2.54 | 3.11 | 1.85 | 1.68 | 1.50 | 1.17 | 1.96 | 1.13 |
| 2017 | 2.18 | 2.52 | 3.26 | 1.82 | 1.56 | 1.46 | 1.16 | 1.84 | 1.14 |
| 2019 | 1.99 | 2.39 | 3.01 | 1.74 | 1.51 | 1.44 | 1.09 | 1.97 | 1.15 |
| 2020 | 1.79 | 2.24 | 2.88 | 1.68 | 1.55 | 1.37 | 1.05 | 1.65 | 1.05 |
| *break* | | | | | | | | | |
| 2021 | 1.99 | 2.08 | 1.17 | 1.88 | 1.52 | 1.37 | 0.98 | 1.62 | – |
| 2022 | 2.09 | 2.21 | 1.07 | 1.77 | 1.54 | 1.33 | 0.95 | 1.64 | – |
| 2023 | 2.20 | 2.16 | 0.97 | 1.70 | 1.53 | 1.37 | 0.97 | 1.65 | – |
| 2024 | 2.15 | 2.18 | 0.99 | 1.70 | 1.52 | 1.41 | 0.99 | 1.43 | – |
| 2025 | 2.24 | 2.04 | 1.01 | 1.72 | 1.44 | 1.48 | 1.01 | 1.50 | – |

† These codes change content at the 2020/21 break. 2419 lost "lawyers" and gained paralegals. Solicitors 2413 became "Solicitors and lawyers" 2412. Finance analysts moved from 3534 to 2422, HR officers from 3562 to 3571, and tax experts from 3535 to 2423 (both moved into major group 2 or regrouped). Read each side of the break separately.

Reading the table:
- **Steady decliners**: accountants (every year 2015→2025), SOC 2010 solicitors, financial accounts managers (3538: 1.61→1.32 over 2011–20), and HR officers to 2022.
- **Spiky**:
  - SOC 2010 2419 peaked at 3.26 in 2017.
  - 1139 bounces ±0.1 a year with CV 4–8%.
  - Taxation experts are flat apart from one step down in 2024. Their CV is 8.6–10%, right at the repo's MAX_CV=10 cut-off.
- **Recent risers**:
  - 2422 is flat 2021–23, then +0.04 and +0.08 in 2024 and 2025.
  - 3571 has its biggest step in 2025 (+0.03).
  - 1139 jumps in 2022–23 and again in 2025.

### 3. Median or top?

| Code | Median rel (pp/yr, 21/22→24/25) | p75 rel | p90 note | Annual gross incl. bonuses (14.7a) rel |
|---|---|---|---|---|
| 1139 | +2.34 | +3.47 | p90/median only 1.71–1.78 (2024–25), and mean/median *fell* 1.17→1.14 | +1.93 |
| 2422 | +2.28 | +3.79 | p90 rel 1.16 (2023) → 1.28 (2025) | +1.85 |
| 3571 | +1.19 | +1.35 | p90 rel 0.71→0.77 (2021→25) | +0.42 |
| 3533 | +1.03 | +4.36 (noisy) | n/a | +0.50 |
| 2412 | −2.06 | −3.70 | p75 rel 1.87 (2021) → 1.60 (2025) | −2.69 |
| 2419 | −3.59 | +0.70 | mean/median 1.40→1.66 (widening skew) | −3.20 |
| 2423 | −3.48 | −1.87 | n/a | −3.34 |
| 2421 | −1.18 | +0.50 | n/a | −1.69 |

- **2422 is a top-end story.** p75 and p90 outpace the median, and the gain survives in annual pay that includes bonuses.
- **1139 is not.** Its distribution *compressed*, which is what you'd expect if a large mid-senior group were added to the code rather than the existing top being bid up.
- **Solicitors and lawyers (2412) lost most at p75**, despite the much-publicised City NQ pay war. The firms raising NQ pay employ a few thousand people out of 135–147k ASHE jobs, and their pay sits above p90, which ASHE suppresses for this code.
- **Bonus check.** For every code, annual gross pay including bonuses (14.7a) has the same sign as the hourly measure. Excluding irregular bonuses doesn't flip any conclusion, though it shrinks the winners' gains by about 0.4–0.8 pp/yr.

### 4. What is inside 1139? (ONS SOC 2020 coding index, Volume 2, version of 27 Aug 2026)

- **What codes there.** 79 index entries code to 1139: 70 carried over from SOC 2010 1139, 8 from 2424 (project and programme directors) and 1 from 1132. Examples:
  - "Director", with no qualifier (several entries)
  - "Manager", with no qualifier
  - "Manager, operations"
  - "Head of strategy", "Head of legal", "Head of internal audit", "Head of complaints", "Head of intellectual property"
  - "Director, programme" / "Director, project"
  - "Director, customer experience", "Director of corporate services"
  - "Chief of staff", "Town clerk", "General secretary (trade union)"
- **Where compliance, risk, ESG and data managers code instead** (same index):
  - "Head of compliance" / "Director, compliance": 2482 (QA & regulatory profs)
  - "Risk consultant/analyst": 2431; risk managers mostly 2440
  - "Sustainability manager": 2152 (Environment profs)
  - "Data protection manager": 2135 (cyber); "data protection adviser": 2419
  - "Financial crime manager": 3319
- **So 1139 is not a "compliance/risk/ESG manager" bucket.** It is a residual for under-specified senior titles. Census 2021 fits that reading: 98k workers, 19.6% self-employed, 25.8% aged 55+, and only 4.8% under 30, the oldest profile in this group.
- **Reclassification signs (repo data).**
  - ASHE jobs went 71k (2021) → 87 → 89 → 114 → 157k (2025), +76% in two years.
  - The rest of major group 1 swung at the same time:
    - 1131: +51k, 2023→25
    - 1111: +44k
    - 1136: +30k
    - 1121 production managers: −79k
  - ONS says it changed validation of returns "particularly higher earners'" in 2024, and moved the 2025 reference date to 30 April (ASHE 2025 bulletin). ASHE is also weighted to LFS major-group totals, and the LFS had a SOC 2020 miscoding problem in 2021–22 (ONS 2022). ONS judged the effect on ASHE "minimal".
  - Verdict: the 1139 pay rise **cannot be read as scarcity**. A code whose headcount nearly doubles in two years while its pay distribution compresses is changing composition. It is plausibly real growth in generic "operations/programme/strategy director" roles, but there is no way to separate that from coding drift. Note too that the repo's 2011–19 result for 1139 is −0.01. The long-window +0.58 is entirely the 2022–25 jump.

---

## Causes

### A. Classification and coding (repo data plus ONS, high confidence)

1. **The 2419 reversal is recoding.**
   - The SOC 2020 index moved 11 entries from 2419 into 2412 (generic "Lawyer", "Lawyer, commercial", "Associate, legal" and others).
   - It moved 9 entries from 3520 into 2419: paralegal, conveyancer, legal executive, litigation executive, legal officer, adjudicator. ONS SOC 2020 Volume 1 lists these reclassifications.
   - The SOC 2010 2419 median was £31–40/hr. The SOC 2020 2419 median is £16–18.
   - So the 2011–19 rise was generic "lawyer / legal counsel" titles (commercial and in-house lawyers). The 2021–25 decline is a paralegal-heavy group adding low-paid jobs: Census 2021 shows 30.5% of 2419 workers under 30, against 17.9% for 2412.
   - Sources: https://www.ons.gov.uk/methodology/classificationsandstandards/standardoccupationalclassificationsoc/soc2020/soc2020volume1structureanddescriptionsofunitgroups ; https://www.ons.gov.uk/methodology/classificationsandstandards/standardoccupationalclassificationsoc/soc2020/soc2020volume2codingrulesandconventions
2. **The 1139 jump** is likely composition or coding (see §4).
3. **Finance analysts and tax experts were moved into SOC major group 2.** Their pre- and post-2021 series are not one population. Taxation experts went from 16–20k jobs (SOC 2010 3535) to 23–36k (SOC 2020 2423) at the break. Code 2423 itself fails the repo continuity check with a jobs ratio of 0.154, because SOC 2010 2423 (management consultants, 127–203k jobs) shares the code number with SOC 2020 2423 (tax experts, 23–36k). **Any pipeline joining on code alone across the break will mix them.**

### B. Demand

- **Finance & investment (2422): rate cycle and bank profits (external, medium confidence).**
  - Higher Bank Rate drove record net interest income in 2023. City A.M. reports £50.3bn combined profits for the five big UK-listed banks in 2024. https://www.cityam.com/ftse-100-lenders-pocket-record-total-profit/ ; https://www.ig.com/uk/news-and-trade-ideas/_uk-banks-brace-for-lower-profits-after-2023-success-240422
  - The 2422 relative gain lands in April 2024 and April 2025 ASHE, after that profit surge. It is concentrated at p75/p90, which fits senior analysts, portfolio managers and advisers.
  - The coding index also places credit risk analysts in 2422.
  - Retail advice plausibly also benefited from Consumer Duty and pension/ISA demand, but there is no direct evidence of that here.
- **Banker bonus cap removed, 31 Oct 2023 (external).**
  - Regulators said the cap had *raised* fixed pay through role-based allowances. Removing it lets firms shift pay back into bonuses.
  - That would *depress* ASHE hourly pay excluding overtime. The fact that 2422 rose anyway, and that annual pay including bonuses also rose, suggests a real demand effect rather than a pay-mix shift.
  - Commentators expected salaries to be sticky, so the full effect may not have arrived by April 2025.
  - https://www.paulhastings.com/insights/client-alerts/the-u-k-abolishes-the-bonus-cap-for-banks ; https://cms.law/en/gbr/legal-updates/removal-of-the-bankers-bonus-cap
- **Regulatory compliance growth (MiFID II 2018, GDPR 2018, Consumer Duty July 2023, AML) is real in quantity, not price.**
  - Compliance titles code to 2482. Its ASHE jobs went 112k→147k (2021→25), hours +9.4%/yr relative, but pay −1.77 pp/yr (repo).
  - The FCA's Consumer Duty firm surveys show 1,230 firms in scope implementing value assessments, but the FCA has published no workforce or pay data. https://www.fca.org.uk/data/consumer-duty-firm-survey-autumn-2023
  - Verdict: regulation created headcount, filled from a broad graduate and associate-professional pool, without a revealed-pay premium at the median.
- **HR officers (3571).**
  - Post-COVID HR workload (hybrid work, absence, restructuring) and the Employment Rights Bill/Act 2024–25 are plausible drivers.
  - CIPD reports 74% of employers expect ERA compliance costs to rise and flags the administrative burden. https://www.cipd.org/uk/knowledge/reports/labour-market-outlook/ ; https://hrzone.com/the-employment-rights-act-risks-halting-recruitment-plans-for-37-of-uk-employers-cipd-finds/
  - Caveat: 3571's index also includes *recruitment consultants*, whose pay is commission-driven. Hiring was weak in 2023–25, which argues *against* a recruiter-led gain.
  - The 3571 rise is small (0.95→1.01×) and partly undoes a 2011–22 slide. Read it as a "catch-up", not a shortage.
- **City legal market (external, stated pay).**
  - Magic Circle NQ pay went from about £100k in 2021 to £125k in 2023 and £150k in 2024. US firms pay £180k. https://www.legalcheek.com/2024/09/slaughter-and-may-raises-newly-qualified-lawyer-pay-to-150000/amp/ ; https://legalcheek.com/2025/09/money-talks-what-nq-solicitors-earn-at-the-uks-top-law-firms/
  - These are firm announcements, so stated pay, and they affect a small elite tier. ASHE 2412 p75 fell relative to all employees. The salary war doesn't reach the occupational median or p75.
  - The SOC 2010 2419 rise (2011–17) may partly reflect growth in well-paid in-house "legal counsel" roles. Law Society data show in-house solicitors growing faster than private practice (+4% vs +1% in 2024). https://www.lawsociety.org.uk/-/media/files/topics/research/annual-statistics-report-2024.pdf

### C. Supply

- **Solicitors: supply is expanding.**
  - England & Wales practising certificate holders reached 167,603 in July 2024, up 3% on the year. Admissions were 9,575, up 15% (Law Society ASR 2024, link above).
  - The roll grew from 168k in 2015 to 216k in 2022 before a roll-cleansing exercise.
  - The SQE (from Sept 2021) widened entry routes.
  - Rising supply and flat ASHE headcount (2412: 135k→147k) are consistent with falling relative pay.
- **Accountancy: membership rising, jobs falling.**
  - The FRC's *Key Facts and Trends 2025* reports UK & Republic of Ireland members of the professional bodies up about 2.5% to about 419k. UK/ROI students rose about 0.9% to about 156k after several years of decline. Students becoming members were up 4.9% to 26.4k.
  - These figures come via trade-press summaries; check the KFAT spreadsheet before quoting them.
  - https://www.frc.org.uk/news-and-events/news/2025/10/frc-highlights-latest-trends-in-accountancy-and-audit/ ; https://www.theaccountant-online.com/news/frc-uk-accountancy-audit-facts-trends/
  - Meanwhile ASHE 2421 jobs fell 115k→83k (2023→25) and relative pay fell. Qualified supply is growing while employee demand for that code is shrinking: a clear non-scarcity signal.
- **Offshoring and AI of routine audit, tax and accounting work (external, medium confidence).**
  - Big Four 2023 graduate intakes were cut: KPMG −29%, Deloitte −18%, EY −11%, PwC −6%. Firms have expanded offshore delivery centres in India, Malaysia and the Philippines. https://accountancyage.com/2025/06/23/the-big-fours-new-favourite-grad-is-ai/?amp=1 ; https://www.cityam.com/?p=2342067
  - The FRC has reportedly raised concerns about offshore "extended team" audit models. That comes from secondary sources and is unconfirmed.
  - This fits the falling headcount and pay for 2421 and the high-visa, lagging-pay pattern.
- **Visa supply in 2021–23 (repo).**
  - On SOC 2010 codes, accountants (25.7 per 1,000 jobs), management consultants (17.3), taxation experts (17.0), finance analysts (16.5) and actuaries/economists (12.7) all recruited from abroad at ≥10/1,000 while their pay lagged. All are flagged `migration_substitute`.
  - In 2025 (SOC 2020), 2422 is still at 11.5/1,000, yet pay rose. Migration damped but did not prevent the 2024–25 analyst pay gain.
  - The July 2025 RQF6 threshold and higher salary floors will cut the sponsorship channel for the associate-professional finance roles (3533, 3534, 3571). https://freemovement.org.uk/migration-advisory-committee-gives-details-of-salary-requirements-and-temporary-shortage-list-reviews/
- **Taxation experts: public-sector pay restraint likely, but unproven.**
  - SOC 2020 2423 includes HMRC tax inspectors and investigators.
  - TaxWatch reports a 40% fall in HMRC "tax professional" civil servants (2016–23), recruitment and retention problems, and senior HMRC pay down 20%+ in real terms since 2010.
  - If HMRC's share of 2423 is material, civil-service pay awards lagging the private sector in 2022–24 would pull the occupational median down. That is consistent with the 2024 step, but ASHE Table 14 can't split public from private.
  - The series is also noisy (CV 8.6–10%, 31k jobs), so the −3.51 has wide error bars.
  - https://www.taxwatchuk.org/?p=4193 ; https://www.taxwatchuk.org/sota24_press_release/

### D. Composition

- When junior work is offshored or automated, the onshore mix becomes more senior, which should *raise* medians. That shows up only weakly:
  - 2421 p75 rel +0.49 vs median −1.19 in 2021–25, a slight top-end tilt.
  - Accountants overall still fell, so any senior-mix effect is swamped.
- 2419 (SOC 2020): adding low-paid paralegal and conveyancing jobs pulls the median down.
- 1139: a big inflow of mid-senior titles raises the median and compresses the spread.

---

## What specifically

| Signal | What the evidence points to | Confidence |
|---|---|---|
| 2422 rise | Senior investment, portfolio, credit-risk and advice roles in 2024–25 (p75/p90 lead), during the high-rate, record-bank-profit period | Medium: timing fits, but there is no regional or sector split in Table 14 |
| 3571 rise | Generalist HR advisers catching up after a decade of relative decline; employment-law workload is plausible | Low–medium |
| 3533 rise | Small, noisy group; "financial controller" and "fund administrator" titles make it composition-sensitive | Low |
| 1139 rise | Vague senior titles (director, operations manager, head of strategy/legal/audit, programme director); headcount nearly doubles | Low as a scarcity signal; likely coding or composition |
| SOC 2010 2419 rise (2011–19) | Generic commercial and in-house "lawyer / legal counsel" titles; peak 2017 | Medium (but non-comparable with SOC 2020) |
| 3542 rise (2011–19) | Commission-heavy business sales execs; annual incl. bonus +0.68. Reversed in SOC 2020 (3552: −1.27) | Low–medium |
| Compliance, risk, financial crime | *Not* risers: 2482 compliance −1.77, 2431 risk analysts −0.42, 3319 financial-crime investigators −1.62, all with fast headcount growth | Medium–high: quantity boom absorbed by supply |

---

## Contrast cases (did not rise)

- **Chartered & certified accountants (2421).**
  - The most consistent decliner: relative pay fell from 1.67× to 1.44× over 2011–25, and hours fell (−8.40%/yr in 2021–25).
  - Highest visa reliance of the group (25.7/1,000).
  - Qualified supply is growing (FRC), while junior work is offshored and automated.
  - Census 2021 counts 171k accountant workers against ASHE's 83–115k. Employer-reported job titles code many qualified accountants elsewhere (1131 financial managers, 3534, 3533). Some of the 2421 headcount fall may be title drift rather than lost jobs.
- **Solicitors (2413 → 2412).**
  - Relative pay fell 1.91→1.68× (2011–20), then 1.88→1.72× (2021–25), with p75 falling hardest.
  - Supply growth (+3%/yr practising certificates, SQE) outweighs the elite NQ salary war.
- **Taxation experts (3535 → 2423).**
  - Flat about 1.9–2.0× under SOC 2010. Under SOC 2020, a 2024 step from 1.65 to 1.43×.
  - Probable causes: public-sector (HMRC) pay restraint, offshoring and automation of compliance work (Making Tax Digital), and high noise. Not a recoding artefact *within* 2021–25, but the series is non-comparable across the break.
- **Legal professionals n.e.c. (2419), 2021–25: −3.64.** Recoding brought in paralegals; that low-paid group then grew from 56k to 87k jobs.
- **Management consultants & business analysts (SOC 2010 2423 −1.72; SOC 2020 2431 −0.42).** Headcount boom (+4%/yr hours) and high visa use (17.3) describe easy entry, not shortage.
- **Actuaries, economists & statisticians (2425 / 2433).** Pay −1.07 and −1.35 with hours +7.1 and +15.2 %/yr. The large inflow of economics and statistics graduates (and visa use of 12.7) points to oversupply relative to price. The actuarial sub-group is probably different, but it can't be separated in ASHE.
- **Financial managers & directors (1131).** Flat to negative in both windows (−0.21, −0.58), with a headcount jump at the break (ratio 1.34). It is a large, diverse group with no scarcity signal.

---

## Caveats

1. **Bonuses.** ASHE hourly pay excluding overtime counts pay *for the April reference period*. Annual bonuses paid outside it are excluded; they are captured in 14.7a annual gross and 14.8a annual incentive pay, which cover employees in the same job for at least a year.
   - The repo checked 14.7a. Signs match for every code, but gains for winners shrink by about 0.4–0.8 pp/yr.
   - For banking/finance, where variable pay can exceed salary, hourly medians understate both level and volatility.
   - ONS itself cites "the way the bonus element of ASHE is captured" as one reason ASHE has diverged from other earnings sources since 2020. https://www.ons.gov.uk/employmentandlabourmarket/peopleinwork/earningsandworkinghours/bulletins/annualsurveyofhoursandearnings/2025
2. **SOC 2020 break.** 2419, 2412, 2422, 2423, 3533, 3534 and 3571 change content or code. SOC 2010 2423 is management consultants; SOC 2020 2423 is taxation experts. SOC 2010 3534 is finance analysts; SOC 2020 3534 is financial accounts managers. Only 1139 and 2421 pass the repo continuity check.
3. **ASHE processing changes.**
   - 2024 brought new validation, "particularly higher earners' returns".
   - The 2025 reference date was 30 April, more than 10 days later than 2024.
   - The sample is smaller since COVID (174k in 2025).
   - ASHE is weighted to LFS major-group totals, and the LFS had SOC 2020 miscoding in 2021–22. https://www.ons.gov.uk/employmentandlabourmarket/peopleinwork/employmentandemployeetypes/articles/theimpactofmiscodingofoccupationaldatainofficefornationalstatisticssocialsurveysuk/2022-09-26
   - All three winners' gains (1139, 2422, 3571) sit in 2024–25, which overlaps these changes.
4. **London concentration.** Table 14 is national, so there is no regional split. Finance and City law pay is heavily London-weighted, and London-specific dynamics (City NQ pay, bank bonuses) are diluted in UK medians. ASHE Table 15 (region × occupation) would be needed.
5. **Noise.** CVs of 8–10% for 1139 (pre-2022), 2419, 2423, 2433 and 3533 mean year-to-year moves of ±0.1× are within sampling error. p90 is suppressed for most of these codes in most years.
6. **Employer-reported titles.** ASHE codes the job title the employer gives. Title inflation ("Director", "Head of …") can move jobs into 1139 or 1131 with no change in the work.
7. **The Census 2021 vs ASHE mismatch is large** for 2421 (171k vs 102k) and 3533 (15k vs 38k), which shows how sensitive these codes are to the coding source.

---

## Sources

Repo data: `output/real_pay_long.csv`, `output/real_pay_soc2010.csv`, `output/real_pay_soc2020.csv`, `output/continuity_check.csv`, `output/census_overlay.csv`; ONS ASHE Table 14 (2011–2025) raw files in `data/raw/ashe14_<year>/` (14.6a, 14.6b, 14.7a, 14.9a).

External:
- ONS SOC 2020 Volume 1 (structure, descriptions, reclassified titles): https://www.ons.gov.uk/methodology/classificationsandstandards/standardoccupationalclassificationsoc/soc2020/soc2020volume1structureanddescriptionsofunitgroups
- ONS SOC 2020 Volume 2 coding index (xlsx, 27 Aug 2026 version): https://www.ons.gov.uk/methodology/classificationsandstandards/standardoccupationalclassificationsoc/soc2020/soc2020volume2codingrulesandconventions
- ONS ASHE 2025 bulletin (SOC break, 2024 validation change, weighting, bonus capture): https://www.ons.gov.uk/employmentandlabourmarket/peopleinwork/earningsandworkinghours/bulletins/annualsurveyofhoursandearnings/2025
- ONS, Impact of miscoding of occupational data (2022): https://www.ons.gov.uk/employmentandlabourmarket/peopleinwork/employmentandemployeetypes/articles/theimpactofmiscodingofoccupationaldatainofficefornationalstatisticssocialsurveysuk/2022-09-26
- Law Society, Annual statistics report 2024: https://www.lawsociety.org.uk/-/media/files/topics/research/annual-statistics-report-2024.pdf
- FRC, Key Facts and Trends in the Accountancy Profession 2025: https://www.frc.org.uk/library/supervision/professional-bodies-supervision/key-facts-and-trends-in-the-accountancy-profession/key-facts-and-trends-in-the-accountancy-profession-2025/ (summary figures via https://www.theaccountant-online.com/news/frc-uk-accountancy-audit-facts-trends/)
- PRA/FCA PS9/23 bonus cap removal (law-firm summaries): https://www.paulhastings.com/insights/client-alerts/the-u-k-abolishes-the-bonus-cap-for-banks ; https://cms.law/en/gbr/legal-updates/removal-of-the-bankers-bonus-cap
- FCA Consumer Duty firm survey, autumn 2023: https://www.fca.org.uk/data/consumer-duty-firm-survey-autumn-2023
- Bank profits: https://www.cityam.com/ftse-100-lenders-pocket-record-total-profit/ ; https://www.ig.com/uk/news-and-trade-ideas/_uk-banks-brace-for-lower-profits-after-2023-success-240422
- Big Four graduate cuts and offshoring (trade press): https://accountancyage.com/2025/06/23/the-big-fours-new-favourite-grad-is-ai/?amp=1 ; https://www.cityam.com/?p=2342067
- TaxWatch on HMRC tax professionals and pay: https://www.taxwatchuk.org/?p=4193 ; https://www.taxwatchuk.org/sota24_press_release/
- CIPD Labour Market Outlook and ERA survey: https://www.cipd.org/uk/knowledge/reports/labour-market-outlook/ ; https://hrzone.com/the-employment-rights-act-risks-halting-recruitment-plans-for-37-of-uk-employers-cipd-finds/
- City NQ pay (law-firm announcements, i.e. stated pay): https://www.legalcheek.com/2024/09/slaughter-and-may-raises-newly-qualified-lawyer-pay-to-150000/amp/ ; https://legalcheek.com/2025/09/money-talks-what-nq-solicitors-earn-at-the-uks-top-law-firms/
- MAC / Skilled Worker RQF6 change: https://freemovement.org.uk/migration-advisory-committee-gives-details-of-salary-requirements-and-temporary-shortage-list-reviews/
