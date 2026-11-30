# Childcare, domestic and school-support "risers": what the data show and why

Scope: nannies and au pairs (SOC20 6116), childminders (SOC10 6122 / SOC20 6114), early education and childcare practitioners (SOC20 3232, with the SOC10 forerunner 6121), higher level teaching assistants (3231), school secretaries (4213), educational support assistants (6126→6113, with teaching assistants 6125→6112 for comparison), cleaning and housekeeping supervisors (6240), housekeepers (6231, with cleaners 9233→9223 for comparison).
Repo data: raw ASHE Table 14 (14.6a hourly pay excluding overtime, 14.6b CVs, 14.9a paid hours) for 2011–2025, and the CPI price quotes for item 440120. Scratch scripts: `/tmp/claude-1000/-home-matt-market-supply-demand-track/982c5a36-b1b8-4752-86ad-a9ac457d62d8/scratchpad/niche/childcare/{series.py,cm.py,nb.py}`; year-by-year output in `series.csv` in the same folder.

## Summary (verdicts)

The adult minimum wage rose 37.0% from April 2021 to April 2025 (£8.91 to £12.21). The all-employee median rose 27.3% (£14.06 to £17.90). Every occupation here sits between 1.05× and 1.36× the NLW. All but one held a **flat multiple of the NLW**, so their gain on the all-employee median is mostly the NLW gaining on the median.

| Occupation | Median/NLW 2021→2025 | Median/all-employee 2021→2025 | Verdict |
|---|---|---|---|
| Nannies & au pairs 6116 | 1.35 → 1.31 (peak 1.39 in 2024) | 0.85 → 0.89 | **Floor-tracking plus noise.** Pay fell slightly against the NLW. No revealed scarcity premium in ASHE PAYE data despite the Brexit au pair cut. |
| Childminders 6122/6114 | ASHE unusable (78% self-employed; SOC20 jobs suppressed) | – | **Supply leaving because the job pays below the floor.** The register fell 57%, while customer prices fell from 0.59× to 0.45× the NLW. This is a squeeze, not scarcity pricing. |
| Early years practitioners 3232 | 1.07 → 1.07 (p25 = 1.01–1.02) | 0.68 → 0.73 | **Floor-driven.** The p25 is the NLW itself. |
| HLTAs 3231 | 1.34 → 1.36 | 0.85 → 0.93 | **Bargaining (NJC spine) plus floor.** The spine has to be lifted to stay above the NLW. ASHE growth (+38%) runs ahead of the NJC mid-spine awards (about +24%); the gap is unexplained drift (increments, regrading, composition). It is not clear scarcity. |
| School secretaries 4213 | 1.24 → 1.24 | 0.79 → 0.85 | **Artefact (jobs/hours) plus bargaining/floor (pay).** The 2024 jobs count of 47k (against 20–28k in other years) is a coding swing: SOC20 4159 lost 147k jobs in the same year. The "+15.6 hours" signal is that swing. |
| Educational support assistants 6113 | 1.16 → 1.18 | 0.73 → 0.81 | **Floor/NJC.** Headcount is up (+15% jobs), consistent with SEND demand. The pay level is still set by the spine. |
| Cleaning & housekeeping supervisors 6240 | 2011: 1.34 → 2021: 1.15 → 2025: 1.17 | 0.72 → 0.80 (2011→25) | **Floor-driven with a compressed differential.** The supervisor/cleaner median ratio fell from 1.22 (2011) to 1.10–1.13 (2019–25). Headcount growth is real demand, but the pay is NLW spillover, not scarcity. |
| Housekeepers 6231 | 2011: 1.24 → 2025: 1.05 | 0.67 → 0.72 | **Floor-driven.** The p25 equals the NLW (1.01). |

Bottom line: none of these is a genuine market-scarcity wage story in the revealed pay data. The closest candidates are:
- **Childminders.** This is a genuine *supply exit* (administrative register), but the price signal moves the wrong way. Parents' prices are capped by government-set funded-hours rates and lag the wage floor, so childminders leave rather than raise prices.
- **Nannies.** London payroll-bureau data show rises slightly above the NLW pace, but ASHE does not.

## Data (repo, revealed)

### NLW multiple and relative pay, year by year (median £/h excluding overtime; jobs in thousands; CV of median %)
SOC 2010 codes up to 2020, SOC 2020 from 2021. A break at 2020/21 is a code-change break, not a market move.

**Nannies & au pairs 6116 (SOC20 only)**
| Year | Jobs | Median | p25 | p75 | CV | Hours | ×NLW | ×all |
|---|---|---|---|---|---|---|---|---|
| 2021 | 15 | 12.00 | 10.46 | 14.16 | 4.4 | 26.7 | 1.35 | 0.85 |
| 2022 | 15 | 12.93 | 11.60 | 14.90 | 4.2 | 30.3 | 1.36 | 0.88 |
| 2023 | 11 | 13.98 | 12.46 | 16.21 | 4.2 | 31.2 | 1.34 | 0.88 |
| 2024 | 13 | 15.85 | 13.80 | 18.50 | 4.8 | 29.4 | 1.39 | 0.93 |
| 2025 | 14 | 15.97 | 14.20 | 18.94 | 5.1 | 31.4 | 1.31 | 0.89 |

The median rose 33% against 37% for the NLW. The 2024 jump of 13% is a single year, and 2025 was flat (+0.8%). With CV around 5% and only about 11–15k jobs, the 2024 to 2025 pattern is within noise. The p25/NLW ratio is flat at about 1.2. The Census 2021 overlay shows 30k workers, 20% self-employed, and 2.8 young workers per old one (young, high-churn). This is a London-heavy code, so the NLW comparison flatters it somewhat (the London Living Wage is not the legal floor).

**Childminders 6122 (SOC10) / 6114 (SOC20)**
| Year | Jobs | Median | ×NLW | CV |
|---|---|---|---|---|
| 2011 | 17 | 8.44 | 1.42 | 5.5 |
| 2015 | 27 | 8.77 | 1.35 | 3.8 |
| 2019 | 25 | 10.00 | 1.22 | 3.9 |
| 2020 | 27 | 10.70 | 1.23 | 4.7 |
| 2021 | – | 9.60 | 1.08 | 8.3 |
| 2023 | 6 | 12.02 | 1.15 | 5.8 |
| 2024 | – | 14.03 | 1.23 | 6.3 |
| 2025 | 5 | 13.00 | 1.06 | 5.5 |

Census 2021 puts **78% of 6114 as self-employed**. ASHE covers only the PAYE minority: childminding assistants, and council or agency-employed staff. Under SOC 2020 the occupation shrinks to 5–6k jobs, and the median swings by ±£1 a year. Over 2011–19 the ASHE multiple fell from 1.42 to 1.22, and the "+0.57 pp/yr" relative gain is just the all-employee median being weak in the 2010s. **The ASHE childminder pay series should not be used.** The "hours +3.4%/yr" in 2011–19 is the employed segment growing (17k to 25k jobs) while self-employed childminders left the register (see below), so it is plausibly reclassification from self-employment into employment.

**CPI price quotes, childminder hourly rate per child (item 440120), April (2019 = August)**
| Year | Quotes | Mean | Median | Median/NLW | London median | Implied 3-child gross/h ÷ NLW |
|---|---|---|---|---|---|---|
| 2011 | 192 | 3.68 | 3.50 | 0.59 | 5.00 | 1.77 |
| 2012 | 136 | 3.78 | 3.50 | 0.58 | 5.00 | 1.73 |
| 2018 | 132 | 4.62 | 4.26 | 0.54 | 6.00 | 1.63 |
| 2019 | 133 | 4.70 | 4.50 | 0.55 | 6.50 | 1.64 |
| 2021 | 117 | 5.10 | 4.50 | 0.51 | 6.75 | 1.52 |
| 2022 | 130 | 5.71 | 5.00 | 0.53 | 7.25 | 1.58 |
| 2024 | 136 | 5.63 | 5.10 | 0.45 | 7.50 | 1.34 |
| 2025 | 134 | 6.18 | 5.50 | 0.45 | 7.90 | 1.35 |

Over 2011–2025 the median customer price rose 57% (3.3%/yr), against +106% for the NLW and +62% for the all-employee median. Over 2021–25 the price rose about 5%/yr against 8.2%/yr for the NLW (`output/service_prices.csv` soc2020 window: price_cagr 2.99 on means, −3.66 pp against earnings). Three children is a typical childminder load (the EYFS ratio allows 3 under-5s), and it is a gross figure before costs. On that basis the hourly revenue of a childminder went from 1.8× to 1.35× the minimum wage that a nursery assistant job would pay. **The revealed price signal is the opposite of scarcity pricing.** The register is shrinking, yet prices are falling relative to the outside option. That is consistent with price caps through funded entitlement rates and with parents substituting to nurseries.

**Early education & childcare practitioners: 3232 (SOC20), forerunner 6121 nursery nurses (SOC10)**
| Year | Code | Jobs | Median | p25 | p75 | ×NLW | p25×NLW | ×all |
|---|---|---|---|---|---|---|---|---|
| 2011 | 6121 | 148 | 7.00 | 6.17 | 9.41 | 1.18 | 1.04 | 0.63 |
| 2016 | 6121 | 176 | 7.85 | 7.20 | 9.53 | 1.09 | 1.00 | 0.65 |
| 2019 | 6121 | 189 | 8.86 | 8.21 | 10.72 | 1.08 | 1.00 | 0.67 |
| 2021 | 3232 | 133 | 9.51 | 8.98 | 10.50 | 1.07 | 1.01 | 0.68 |
| 2022 | 3232 | 85 | 10.06 | 9.51 | 11.05 | 1.06 | 1.00 | 0.68 |
| 2023 | 3232 | 99 | 11.16 | 10.54 | 12.39 | 1.07 | 1.01 | 0.70 |
| 2024 | 3232 | 114 | 12.29 | 11.62 | 13.66 | 1.07 | 1.02 | 0.72 |
| 2025 | 3232 | 116 | 13.04 | 12.47 | 14.51 | 1.07 | 1.02 | 0.73 |

The multiple has been pinned at 1.07 for five years and the p25 is the NLW. The 2022 jobs dip from 133k to 85k is a SOC20 split artefact: work moved between 3232 practitioners and 6111 assistants (6111: 95, 94, 92, 92, 87k). The scan's p75 basis (+3.21 pp/yr) reflects the p75 rising from 1.18× to 1.19× the NLW, which is also flat. Verdict: floor-driven.

**HLTAs 3231 (SOC20 only)**
| Year | Jobs | Median | p25 | p75 | CV | ×NLW | ×all |
|---|---|---|---|---|---|---|---|
| 2021 | 47 | 11.97 | 10.68 | 13.62 | 2.5 | 1.34 | 0.85 |
| 2022 | 32 | 12.69 | 11.74 | 13.68 | 1.7 | 1.34 | 0.86 |
| 2023 | 38 | 13.91 | 12.51 | 15.85 | 2.6 | 1.33 | 0.87 |
| 2024 | 39 | 15.40 | 13.61 | 17.41 | 2.5 | 1.35 | 0.90 |
| 2025 | 43 | 16.57 | 14.92 | 18.89 | 1.7 | 1.36 | 0.93 |

**School secretaries 4213** (2011: 9.23, ×1.56; 2016: 9.96, ×1.38; 2020: 10.54, ×1.21)
| Year | Jobs | Median | p75 | CV | ×NLW | ×all |
|---|---|---|---|---|---|---|
| 2021 | 24 | 11.04 | 12.70 | 3.0 | 1.24 | 0.79 |
| 2022 | 21 | 11.51 | 13.58 | 4.0 | 1.21 | 0.78 |
| 2023 | 20 | 12.71 | 15.76 | 4.4 | 1.22 | 0.80 |
| 2024 | **47** | 13.57 | 15.82 | 2.0 | 1.19 | 0.80 |
| 2025 | 28 | 15.16 | 17.80 | 2.1 | 1.24 | 0.85 |

In 2024, 4159 "other administrative n.e.c." fell from 937k to 790k and 4213 more than doubled. Both moves reverse in part in 2025, which points to ONS coding of admin job titles rather than hiring. The scan's SOC20 window compares the 2021–22 average (22.5k) with 2024–25 (37.5k) and so prints jobs +18.6%/yr and hours +15.6%/yr. **Both are artefacts.** The 2025 pay jump of 11.7% follows the 2024 dilution. Across the whole series the NLW multiple fell from 1.56 (2011) to about 1.22, so the long window shows −0.15 pp/yr.

**Educational support assistants 6126 → 6113** (teaching assistants 6125 → 6112 in brackets)
| Year | Jobs | Median | ×NLW | ×all |
|---|---|---|---|---|
| 2011 | 130 (328) | 8.16 (8.29) | 1.38 (1.40) | 0.74 (0.75) |
| 2016 | 151 (356) | 8.80 (8.92) | 1.22 (1.24) | 0.73 (0.74) |
| 2020 | 161 (346) | 10.05 (10.16) | 1.15 (1.17) | 0.74 (0.74) |
| 2021 | 145 (305) | 10.31 (10.32) | 1.16 (1.16) | 0.73 (0.73) |
| 2022 | 141 (290) | 10.98 (11.20) | 1.16 (1.18) | 0.75 (0.76) |
| 2023 | 150 (262) | 11.96 (12.35) | 1.15 (1.19) | 0.75 (0.77) |
| 2024 | 165 (295) | 13.13 (13.29) | 1.15 (1.16) | 0.77 (0.78) |
| 2025 | 167 (319) | 14.43 (14.40) | 1.18 (1.18) | 0.81 (0.80) |

From 2011 to 2016 the multiple fell from 1.38 to 1.22 as the NLW arrived, and it has been flat since. Headcount grew (6113 +15% over 2021–25), which together with pay tracking the floor fits "demand met at a fixed, administratively set price".

**Cleaning & housekeeping supervisors 6240** (cleaners 9233 → 9223 in brackets)
| Year | Jobs | Median | p25 | ×NLW | Supervisor/cleaner median | ×all |
|---|---|---|---|---|---|---|
| 2011 | 41 (619) | 7.93 (6.50) | 6.89 | 1.34 | 1.22 | 0.72 |
| 2014 | 44 (615) | 7.91 (6.87) | 7.00 | 1.25 | 1.15 | 0.69 |
| 2016 | 47 (577) | 8.53 (7.50) | 7.68 | 1.18 | 1.14 | 0.71 |
| 2019 | 49 (582) | 9.62 (8.67) | 8.75 | 1.17 | 1.11 | 0.73 |
| 2021 | 45 (542) | 10.21 (9.28) | 9.20 | 1.15 | 1.10 | 0.73 |
| 2023 | 59 (518) | 12.01 (10.90) | 11.00 | 1.15 | 1.10 | 0.75 |
| 2025 | 54 (507) | 14.28 (12.63) | 13.14 | 1.17 | 1.13 | 0.80 |

The CV is about 1.5–2.5% (precise), the code is continuous across 2020/21, and there is no jump. The scan's "pay AND hours beating the market" is real for hours: supervisor jobs rose from 41k to 54k while cleaner jobs fell from 619k to 507k, so the supervisory share of cleaning rose from 6.6% to 10.6%. The pay gain is the floor, though. The supervisor premium over cleaners was compressed from 22% to 10–13% as the NLW rose. That is the opposite of a scarcity premium; at most it is a small partial restoration of the differential in 2024–25 (from 1.10 to 1.13).

**Housekeepers 6231**: 2011 median £7.37 (×1.24 NLW, p25 1.06×); 2016 £7.89 (×1.10); 2021 £9.80 (×1.10); 2025 £12.82 (×1.05, p25 £12.36 = 1.01× NLW). Jobs are flat at 34–50k (noisy) and hours per job fell from 28.9 to 24.8. Floor-driven, and the multiple is eroding.

## Causes per occupation

### Childminders: supply exit under capped prices (administrative evidence, strong)
- **Ofsted register (revealed).** 57,400 childminders at 31 Aug 2012 (Ofsted 2016 key findings); 16,600 (29%) fewer by Aug 2018; 26,550 at Mar 2024; 25,300 at Mar 2025 (−5%; 1,620 joiners, 2,870 leavers); 24,700 at Mar 2026 (−2%; 1,690 joiners, 2,320 leavers). That is **−57% since 2012**, which **verifies** the brief's "~57k to ~25k". Places fell far less than provider numbers: −11% against −27% by 2018, and childminders still offer 153k places (12% of all places) in 2025. Childcare on non-domestic premises (nurseries) rose to 27,500 providers (+2%) and 1.13m places. The market is consolidating into group settings rather than losing capacity.
- **Why they leave (DfE SCEYP 2024, a provider survey by London Economics, partly stated):**
  - Childminders' notional median hourly pay was **£9.47 in 2024, below the £11.44 NLW**. They are self-employed, so the NMW does not bind.
  - The median childminder's income-to-cost ratio was **0.91**, against 1.03 for private group providers.
  - Unit costs rose only 4% for childminders against 14% for voluntary providers.
  - Parent fees are 71% of childminder income.
  - Median childminder parent fees are the lowest of any provider type (£5.80 for under-2s and 2-year-olds).
- **The funded-hours expansion is a demand shock at government-set prices.** The working-parent entitlement was extended to 2-year-olds (15h from April 2024), to 9-month-olds (15h from Sept 2024), and to 30h for under-5s from Sept 2025. The median 2-year-old funding rate rose 35%, from £5.57 to £7.54 (2023 to 2024), and for childminders it exceeds the parent fee by £1.75/h. For 3–4-year-olds the median rate is £5.24, close to childminder fees. Local authority under-2s rates for 2025–26 are about £10–11/h (e.g. North Yorkshire £10.48, Bristol proposal £10.96). So the expansion *raised* per-hour income for childminders' funded under-3 places. The register decline slowed (−5% to −2%) but did not reverse. Prices for unfunded hours, the CPI quote, still lag the NLW. This is a revealed signal that the binding constraint is the outside option (NLW employment, the 2024–25 NLW jumps of 9.8% and 6.7%) plus regulatory fixed costs (Ofsted registration, EYFS paperwork), not scarcity pricing. Inference: a falling price/NLW ratio in a shrinking self-employed trade means the remaining childminders cannot pass costs on. Parents can switch to subsidised nursery places whose rates the state sets.

### Early years practitioners: NLW floor plus funding-rate pass-through
- ASHE p25 equals the NLW and the median is 1.07× it, flat for 2021–25. SCEYP 2024 (survey of providers' payroll): median pay for all childcare staff was £12.50 (+11% on 2023, against +9.8% for the NLW). Private group-based providers had a median of **£12.13 = 1.06× NLW**, matching ASHE 3232. School-based providers had a median of £17.95 because they employ more Level 6 staff. About 5% of staff aged 21+ were paid below the NLW. NFER (2025) finds the top quartile earns only 24% more than the bottom quartile, which is very compressed.
- The cause is the floor. Funded rates are uprated by DfE largely to cover NLW costs, so wages are pass-throughs of two administered prices: the NLW and the EYNFF rate. Expansion-driven hiring shows up in headcount (3232 from 99k to 116k over 2023–25), not in the wage multiple.

### HLTAs, educational support, TAs, school secretaries: NJC bargaining structure plus the NLW floor
- Almost all school support staff in maintained schools, and most in academies, are on the **NJC Green Book spine**. Awards by year:
  - 2022: **£1,925 flat** on all points, worth **10.5% at the bottom** (SCP1, £18,333) and **4.04% at SCP43** (NIPSA; Milton Keynes; ASCL).
  - 2023: £1,925 flat on SCP 2–43. SCP1 was deleted and the bottom became £11.59/h (LGA; GMB; Devon).
  - 2024: **£1,290 flat**, worth **5.77% at SCP2** and 2.50% at SCP43 (LGA employers' table; ASCL).
  - 2025: **3.2% across the board**, agreed 24 July 2025 (GMB/LGA). SCP2 is deleted from April 2026.
  - 2021: 1.75% (2.75% at the bottom), agreed Feb 2022. This figure is from memory of the LGA circular and was not re-verified.
- ASHE April timing means the 2021→2025 window captures the 2021–2024 awards. The bottom of the spine had to be raised to stay above the NLW, and flat-£ awards give the largest percentage rises to the lowest points. That is why TAs and educational support assistants (about 1.16–1.18× NLW) move one-for-one with the NLW: **bargaining structure, not scarcity**.
- **HLTA residual.** The HLTA median rose 38% and its p25 rose 40%, but by my arithmetic the mid-spine points where HLTAs typically sit (about SCP 17–25) got only about 24% cumulatively from the 2021–24 awards. TAs (+40%) and educational support assistants (+40%) also beat the spine. Possible explanations are increments, regrading of TA roles into HLTA or Level 3 roles (the SEND support load), term-time/weeks methodology changes, academy-specific scales, and composition (HLTA sample 32–47k). ASHE cannot tell these apart. It is a candidate for real drift, but it is not shown to be scarcity.
- **SEND demand (administrative).** EHC plans numbered 638,700 in Jan 2025 and 718,800 in Jan 2026 (+12.5%; DfE). The School Workforce Census shows 401,892 TAs (288,812 FTE) in Nov 2025, +6,314 on the year, with FTE rising every year since 2019/20 and about 25k above 2017. DfE's Feb 2025 school leader survey (stated) says 89% of TAs support more SEND pupils at once. This is consistent with headcount growth in 6113 and 6112 at an administered wage. The demand is met by hiring at spine rates, which together with flat NLW multiples implies schools are not short enough of staff to bid above the spine. The "supply leaving" label on HLTAs (hours −0.26%/yr) comes from the 47k→32k drop in 2022 sample jobs and is noise.

### Nannies & au pairs: Brexit supply cut is real, but ASHE shows no premium over the NLW
- **Migration (stated and official).** There has been no au pair immigration route since free movement ended (31 Dec 2020). The Home Office (Nov 2021) rejected a dedicated au pair visa and pointed to the Youth Mobility Scheme, which excludes EU nationals. Before Brexit more than 90% of UK au pairs were from Europe (agency and IAPA claims; one agency reported applications down 90%). The UK–EU May 2025 summit committed to a "youth experience scheme" on terms still to be agreed.
- **ASHE (revealed, PAYE nannies only).** The median/NLW ratio did not rise (1.35 to 1.31). Total paid hours fell 2.55%/yr against the market, and jobs fell from 15k to 14k (−3.45%/yr against the 2021–22 average). That means **supply leaving with pay tracking the floor**. Au pairs, where present in PAYE, are paid near the minimum, and their exit should *raise* the measured median through composition. Even so, the multiple is flat.
- **Nannytax payroll-bureau data (stated by the firm; based on the gross salaries its clients agree, so semi-revealed).** London average gross was £16.48/h in 2022/23 (+7.6%) and £21.63 inner London live-out in 2025/26 (outer London and Home Counties £22.64). That is roughly +31% over three years against +28.5% for the NLW (2022→2025). It is consistent with a modest London premium above the NLW pace that the national ASHE median dilutes. City AM/Nannytax attribute it to nursery-place shortages, a stated claim. Return-to-office demand: no revealed evidence found, so it is not supported.
- Verdict: floor-tracking nationally. There is a possible small London scarcity premium, but it is not established from ASHE.

### Cleaning & housekeeping supervisors / housekeepers: NLW spillover plus more supervisory layers
- The supervisor's median is set as a differential over cleaners at the NLW. The differential collapsed from 22% to 10% as the NLW outpaced the median (2011–21) and edged back to 13% by 2025. That is spillover from the floor, not scarcity.
- Headcount is the genuine signal. Supervisors rose from 41k to 54k while cleaners fell from 619k to 507k, so the supervisor share of cleaning jobs rose from 6.6% to 10.6%. Hypotheses, not verified: contract-cleaning consolidation (outsourced FM providers formalising supervisor grades), post-COVID hygiene specs, and hotel housekeeping supervision in 6240 (SOC20 "cleaning and housekeeping managers"). I found no administrative source on contract-cleaning consolidation in the time available. Treat it as open.
- Housekeepers (6231) are pure floor: p25 = NLW, multiple 1.24 → 1.05.

## What specifically
- **Childminders.** The decline is concentrated among self-employed home-based providers. Group settings (private nurseries) are taking over the places. London childminder prices are highest (£7.90/h per child in 2025) but rose at the same rate as elsewhere (+58% since 2011).
- **Early years.** The pay gap is by employer type (school-based £17.95, private group £12.13) and qualification (42% Level 6 in school settings against 11% in group settings), not by scarcity.
- **School support.** The movers are generic TAs, SEND support and HLTA roles in maintained schools and academies on the NJC spine. Special schools average about 41 TAs each against 11 in primary schools (NFER). Pay drift above the spine is visible for HLTAs and TAs but is unexplained.
- **Nannies.** London and the Home Counties, live-out, full-time. The national ASHE median is about £16 against more than £21 in London (Nannytax).
- **Cleaning supervisors.** Growth is in supervisor headcount, not in the premium.

## Caveats
- ASHE excludes the self-employed. That covers 78% of childminders and 20% of nannies (Census 2021). For childminders the CPI quote and the Ofsted register are the only revealed evidence.
- Small codes: nannies have 11–15k jobs (CV ~5%), HLTAs 32–47k (sample swings of ±15k), and childminders under SOC20 are mostly suppressed.
- SOC 2010 → 2020 splits: 6121 nursery nurses split into 3232 and 6111, and 6125/6126 became 6112/6113 with a different boundary. SOC20 4213/4159 had coding swings in 2024.
- The NJC award arithmetic for HLTA mid-spine points is my estimate. The exact SCP for HLTAs varies by local authority and academy trust.
- CPI childminder quotes are list prices per child per hour (about 130 quotes a year, rounded and sticky). They exclude funded hours and extra charges. The 2019 quotes are from August.
- SCEYP pay figures changed methodology in 2023 and 2024 (weeks contracted, validation), so year-on-year comparisons from SCEYP are approximate.

## Sources
Repo: `data/raw/ashe14_2011…2025` (ONS ASHE Table 14), `data/raw/cpi_quotes` (ONS CPI price quotes, item 440120), `output/census_overlay.csv`, `output/service_prices.csv`.

Administrative / official (revealed):
- Ofsted, Childcare providers and inspections as at 31 March 2025 (main findings): https://www.gov.uk/government/statistics/childcare-providers-and-inspections-as-at-31-march-2025/main-findings-childcare-providers-and-inspections-as-at-31-march-2025
- Ofsted, as at 31 March 2026: https://www.gov.uk/government/statistics/childcare-providers-and-inspections-as-at-31-march-2026/main-findings-childcare-providers-and-inspections-as-at-31-march-2026
- Ofsted, as at 31 August 2018 (decline since 2012, places −11%): https://www.gov.uk/government/statistics/childcare-providers-and-inspections-as-at-31-august-2018/childcare-providers-and-inspections-as-at-31-august-2018-main-findings
- Ofsted key findings 31 Aug 2016 (57,400 in Aug 2012): https://dera.ioe.ac.uk/id/eprint/27829/1/Childcare%20providers%20and%20inspections%20key%20findings%20as%20at%2031%20August%202016%20-%20GOV.UK.pdf
- DfE EHC plans 2025/2026: https://explore-education-statistics.service.gov.uk/find-statistics/education-health-and-care-plans
- DfE School workforce in England Nov 2025: https://www.gov.uk/government/statistics/school-workforce-in-england-november-2025
- DfE early years funding 2025–26 operational guide: https://www.gov.uk/government/publications/early-years-funding-2025-to-2026/early-years-entitlements-local-authority-funding-operational-guide-2025-to-2026 ; North Yorkshire EY funding consultation: https://cyps.northyorks.gov.uk/sites/default/files/Leadership/Finance%20Governance/North%20Yorkshire%20Council%20-%202025-26%20Early%20Years%20Funding%20Consultation.pdf
- NJC pay agreements:
  - LGA 2024: https://www.local.gov.uk/our-support/workforce-and-hr-support/local-government-services/local-government-services-pay-2
  - GMB 2025: https://www.gmb.org.uk/assets/media/documents/lgs-pay-01apr25-v2-24jul25.pdf
  - ASCL 2024/25: https://ascl.org.uk/Help-and-Advice/my-employment-pay-conditions-and-pension/Pay-and-conditions/NJC-Support-Staff-Pay-Award-2024-25
  - ASCL 2022: https://ascl.org.uk/Help-and-Advice/my-employment-pay-conditions-and-pension/Pay-and-conditions/NJC-Pay-Award-2022
  - NIPSA 2022 (10.5% / 4.04%): https://nipsa.org.uk/nipsa-in-action/nipsa-latest/986-njc-pay-offer-2022-23
  - Devon 2023: https://www.devon.gov.uk/schcomms/?p=8435

Provider survey (part revealed, part stated):
- DfE/London Economics, Providers' finances: evidence from the 2024 SCEYP (Sept 2025): https://dera.ioe.ac.uk/id/eprint/41489/1/Providers__finances_Evidence_from_the_2024_Survey_of_Childcare_and_Early_Years_Providers.pdf

Stated / industry:
- Nannytax salary guide 2025/26: https://www.nannytax.co.uk/salary-guide-press-release
- Nannytax 2022/23: https://www.nannytax.co.uk/news/how-have-nanny-salaries-changed-in-the-last-5-years
- Au pairs after Brexit:
  - Au Pair World: https://www.aupairworld.com/en/node/1179
  - Gulf News/AFP: https://gulfnews.com/world/europe/britains-au-pair-system-killed-by-brexit-1.1614140048235
  - workpermit.com on the Home Office rejection (Nov 2021): https://workpermit.com/news/dedicated-uk-visa-au-pairs-dismissed-20211111
  - IAPA 2025: https://iapa.org/2025/05/21/new-hope-for-eu-uk-youth-exchange/
- NFER early years pay compression (via Workplace Journal): https://workplacejournal.co.uk/2025/09/low-pay-and-poor-career-progression-holds-back-early-years-childcare-workforce-nfer/
