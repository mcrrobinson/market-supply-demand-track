# Why rail pay rose (or didn't): train drivers, rail travel assistants, rail operatives, track workers

Written 2026-11-02. Repo data: ASHE Table 14 (2011–2025), Census 2021 overlay. External: ORR statistics, DfT/gov.uk, union and trade press. The scratch scripts and extracted series are in `/tmp/claude-1000/-home-matt-market-supply-demand-track/982c5a36-b1b8-4752-86ad-a9ac457d62d8/scratchpad/niche/rail/`: `series.py`, `ratios.py`, `series.csv`, `t3128.csv` (ORR cancellations by cause) and `agg3128.py`.

## Summary: verdict per occupation

| Occupation (SOC 2010 / SOC 2020) | What the repo data shows | Verdict |
|---|---|---|
| **Train and tram drivers** (8231 / 8231) | Missing from the scan only because of ASHE suppression (details below). Pay was 2.0× the all-employee median in 2011, 2.28× in 2019, **2.00× in 2024** and about 2.13–2.18× in 2025. Real pay was £32.9 in 2011, £38.6 in 2019, £35.5 in 2024 and about £38–39 in 2025 (April-2025 £). On 2011–19 the gap to all employees grew by +1.4 pp/yr. On 2021–25 it fell by about −2 pp/yr. Over 2011–25 it was roughly 0 pp/yr. | **Bargaining (monopoly employer, DfT-funded), with a real but secondary supply constraint.** The 2011–19 gains came from franchise-era deals. 2019–24 was a pay freeze at DfT operators, so drivers lost ground to all employees. 2025 is the back-dated catch-up from the 2024 settlement. Real pay ends 2025 where it was in 2019. |
| **Rail travel assistants**: guards, conductors, train managers, station and ticket staff (6215 / 6214) | **2011–19:** 1.22× the all-employee median rising to 1.32×, all of the gain by 2015. Pay *fell* as a multiple of the minimum wage, from 2.28× to 2.13×. **2021–25:** 1.19× to 1.27× the all-employee median, but 1.18× as late as 2024, so the whole rise is one year (2024→25: +13.2% nominal). Headcount in the sample moved from 15k to 24k that year. | **Bargaining catch-up plus one noisy year.** Not floor-driven, because the median is 1.86× the minimum wage. Not scarcity: the multiple of the minimum wage was flat at 1.88× → 1.86× over 2021–25. The +1.62 pp/yr headline is the RMT settlement landing in April 2025, combined with a possible change in sample mix. |
| **Rail transport operatives**: signallers, shunters, crossing keepers (8234 / 8234) | Relative pay fell: 1.43× → 1.36× on 2011–19 and 1.44× → 1.35× on 2021–25. Paid overtime for full-timers fell from 10.5 to 6.6 h/week, and mean paid hours from 45.2 to 41.9. Annual pay held up better than hourly pay. | **Demand falling / employer restructuring.** Network Rail settlements (5% + 4% in 2022–23, then 4.5%) ran below the all-employee rise. Overtime was squeezed out. |
| **Rail construction and maintenance operatives**: track workers (8143 / 8153) | Very noisy: 5–14k jobs, CV of the median 6–13%. On 2011–19, 1.14× → 1.02× the all-employee median. On 2021–25, 1.11× → 1.14×, with a hump of 1.25× in 2022–23. The bottom decile was 1.21× → 1.13× the minimum wage, so the bottom is being pulled toward the floor. | **Falling: easy-entry, contractor and agency labour, plus Network Rail's "Modernising Maintenance".** No scarcity. |
| **Signallers** | Not separately coded in SOC 2010 or SOC 2020. They sit inside 8234 (ONS index: "signalman (railways)", "shunter"). | See 8234. |

**Bottom line.** Rail pay growth is mainly **bargaining power exercised against a single, state-funded employer**, not scarcity cleared through the market. The best revealed scarcity signal is ORR's count of trains pre-cancelled because no train crew was available. It was high in 2023–24 and collapsed within months of the September 2024 pay settlement and the rest-day-working deals. That pattern points to *withheld voluntary overtime* during the dispute, not a missing stock of drivers. ORR's finance data says the same from the employer side. FTE staff at franchised operators rose 6.6% in five years, while **average real staff cost per FTE fell 6.2%** (2019-20 → 2024-25).

---

## 1. Why train drivers are missing from the scan (checked in the raw ASHE files)

- ASHE 14.6a (hourly pay excluding overtime) prints the 8231 median as **`x` in 2022 and 2025**. In 2019 the 14.6b CV cell is **`.`**, which is not ≤ 10, so `load_year` blanks that median too.
- Each scan endpoint averages two years and needs every year present. That knocks out SOC 2010 (2018-19 endpoint), SOC 2020 (both 2021-22 and 2024-25) and the long window.
- The cause looks like **bunching on pay scales** rather than a small sample. The occupation has 19–28k jobs, and its CV of the mean is only 1.9–2.4%.
  - In 2025 the 14.6a percentiles are p25 £34.94, p30 £35.94, p40 £37.40, p60 £38.97 and p70 £40.35. Most drivers sit on a handful of operator pay points, so the estimated sampling error of the median is unstable and ONS suppresses it. This is an inference: ONS does not say why.
- Workaround used here: the **gross** hourly median (14.5a), marked "gross" in the tables. In years where both measures exist, gross runs 1.5–3.3% above the excl-overtime median, so the 2025 excl-overtime median is about **£38.0–38.2**. The p40–p60 interpolation gives £38.2.
- **Possible repo bug in `matched.csv`:** rows `8233→8234 Rail transport operatives` and `6214→6214 Rail travel assistants` pair the wrong SOC 2010 codes. In SOC 2010, 8233 is *Air* transport operatives and 6214 is *Air* travel assistants. The correct pairs are 8234→8234 and 6215→6214. Their SOC 2010 figures (−1.37, −5.05) should not be used.

## 2. Year-by-year data (ASHE Table 14, all employees)

Column definitions:
- **Median:** hourly pay excluding overtime (gross where marked).
- **Real25:** the median in April-2025 £ (CPIH).
- **×MW:** median ÷ adult minimum wage.
- **×all:** median ÷ all-employee median.
- **Hrs:** mean total paid hours per week.
- **OT:** full-time mean paid overtime hours per week.
- **CV:** CV of the median.

### Train and tram drivers (8231)

| Year | Jobs k | Median £ | Real25 | p10 | p25 | p75 | CV | Hrs | OT | Annual median £ | ×MW | ×all |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2011 | 21 | 22.28 | 32.88 | 14.37 | – | – | 1.5 | 38.9 | 3.0 | 42,484 | 3.76 | 2.01 |
| 2012 | 23 | 23.40 | 33.60 | 13.81 | – | 24.40 | 1.8 | 38.7 | 3.5 | 44,578 | 3.85 | 2.08 |
| 2013 | 26 | 24.15 | 33.93 | 14.19 | 21.47 | – | 0.9 | 38.7 | 3.3 | 46,707 | 3.90 | 2.09 |
| 2014 | 25 | 24.83 | 34.33 | 13.32 | 22.86 | – | 1.9 | 38.6 | 3.4 | 47,955 | 3.94 | 2.15 |
| 2015 | 26 | 26.31 | 36.27 | 18.30 | 24.50 | – | 1.0 | 38.4 | 3.1 | 49,838 | 4.05 | 2.24 |
| 2016 | 25 | 25.56 | 34.99 | 18.50 | 24.33 | 27.77 | 1.7 | 38.9 | 3.5 | 49,714 | 3.55 | 2.11 |
| 2017 | 29 | 27.14 | 36.21 | 18.87 | 25.09 | 27.89 | 0.4 | 38.8 | 3.4 | 52,748 | 3.62 | 2.19 |
| 2018 | 26 | 28.33 | 36.98 | 17.87 | 25.28 | 30.69 | 2.0 | 38.8 | 3.6 | 53,311 | 3.62 | 2.23 |
| 2019 | 28 | 30.13 | 38.56 | 15.38 | 26.78 | 31.71 | `.` | 39.3 | 4.0 | 56,102 | 3.67 | 2.28 |
| 2020 | 28 | 30.13 | 38.20 | 14.93 | 27.98 | 32.93 | 1.0 | 36.9 | 2.2 | 55,546 | 3.46 | 2.20 |
| 2021 | 28 | 31.22 | 38.94 | 16.23 | 25.95 | 33.11 | 1.5 | 38.0 | 3.0 | 59,031 | 3.50 | 2.22 |
| 2022 | 26 | 32.29 gross (excl `x`) | 37.36 | 19.31 | 27.76 | 35.56 | `.` | 38.1 | 3.0 | 58,861 | 3.40 | 2.19 |
| 2023 | 21 | 32.24 | 34.60 | 18.27 | 28.16 | 35.36 | 1.4 | 38.7 | 3.1 | 63,820 | 3.09 | 2.02 |
| 2024 | 19 | 34.08 | 35.50 | 17.08 | 28.56 | 37.30 | 3.4 | 38.4 | 3.4 | 63,861 | 2.98 | 2.00 |
| 2025 | 28 | 38.97 gross (excl ≈38.1) | 38.97 | 19.08 | 34.94 | 40.60 | `x` | 37.1 | 2.8 | 76,195 | 3.19 | 2.18 (≈2.13 excl) |

What the table shows:
- **2011–19 was steady**, with no single jump. Real pay rose 17% while all-employee real pay was roughly flat, so pay relative to all employees grew by about **+1.4 pp/yr**.
- **2019–24: real pay fell 8%** (£38.6 → £35.5). As a multiple of the minimum wage, pay fell from 3.67× to 2.98×, so the minimum wage caught up on drivers. This is the DfT-operator pay freeze.
- **2024→25: about +12% nominal in one year.** The settlement was paid in autumn 2024 and back-dated, so April 2025 is the first ASHE survey to show it. p25 jumps from £28.6 to £34.9, which means the bulk of the scale moved.
- There is **no SOC-change artefact**: 2019→2021 is smooth (2.28 → 2.22× the all-employee median).
- **Headcount in ASHE is noisy** (19–29k) and shows no trend. Hours and overtime are flat. Overtime in ASHE counts paid overtime hours, so rest-day working shows up only partly.
- **p10 at about £15–19** covers trainee and tram drivers. The mean sits *below* the median, so the distribution is left-skewed.

### Rail travel assistants (6215 → 6214)

| Year | Jobs k | Median £ | Real25 | p10 | p25 | p75 | CV | Hrs | OT | ×MW | p10 ×MW | ×all |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2011 | 22 | 13.54 | 19.98 | 9.61 | 11.60 | 16.54 | 3.7 | 39.6 | 4.4 | 2.28 | 1.62 | 1.22 |
| 2013 | 28 | 14.25 | 20.02 | 8.18 | 11.71 | 16.64 | 2.9 | 37.3 | 4.4 | 2.30 | 1.32 | 1.24 |
| 2015 | 23 | 15.62 | 21.53 | 10.50 | 12.82 | 18.68 | 3.8 | 38.3 | 3.7 | 2.40 | 1.62 | 1.33 |
| 2016 | 23 | 15.52 | 21.24 | 10.71 | 13.19 | 18.06 | 4.0 | 39.1 | 4.5 | 2.16 | 1.49 | 1.28 |
| 2017 | 24 | 16.53 | 22.06 | 11.12 | 13.80 | 18.89 | 3.3 | 39.8 | 4.4 | 2.20 | 1.48 | 1.33 |
| 2018 | 24 | 16.41 | 21.42 | 10.95 | 13.10 | 19.10 | 4.3 | 38.6 | 3.4 | 2.10 | 1.40 | 1.29 |
| 2019 | 23 | 17.51 | 22.41 | 10.86 | 14.32 | 20.24 | 3.7 | 38.7 | 3.6 | 2.13 | 1.32 | 1.32 |
| 2020 | 18 | 16.38 | 20.77 | 12.29 | 14.12 | 20.65 | 5.3 | 37.7 | 2.8 | 1.88 | 1.41 | 1.20 |
| 2021 | 22 | 16.73 | 20.87 | 12.62 | 14.37 | 19.82 | 3.3 | 36.9 | 2.5 | 1.88 | 1.42 | 1.19 |
| 2022 | 16 | 16.88 | 19.53 | 12.21 | 14.04 | 20.01 | 6.1 | 37.1 | 3.5 | 1.78 | 1.29 | 1.15 |
| 2023 | 19 | 18.64 | 20.01 | 12.99 | 14.28 | 21.51 | 5.1 | 38.2 | 3.1 | 1.79 | 1.25 | 1.17 |
| 2024 | 15 | 20.09 | 20.93 | 14.93 | 16.86 | 22.71 | 5.1 | 38.3 | 3.8 | 1.76 | 1.31 | 1.18 |
| 2025 | 24 | 22.74 | 22.74 | 15.74 | 18.22 | 26.16 | 4.4 | 38.3 | 3.6 | 1.86 | 1.29 | 1.27 |

What the table shows:
- **Real pay was £20.0 in 2011, £22.4 in 2019, £20.9 in 2024 and £22.7 in 2025.** Over 2019–25 it is flat in real terms.
- **The SOC 2020 +1.62 pp/yr comes from the 2025 jump.** p75 rose from £22.71 to £26.16 (+15%) and headcount from 15k to 24k in a single year. That points to some change in sample or mix (more train managers or guards) on top of the settlement.
- **The 2020/21 break is smooth** (1.20 → 1.19× the all-employee median).
- **Minimum-wage test:** the median was a flat 1.88× → 1.86× the minimum wage over 2021–25, and fell from 2.28× to 2.13× over 2011–19. These are not "winners" against the floor. They are well above it, so the floor is not driving them either.

### Rail transport operatives (8234; includes signallers)

| Year | Jobs k | Median £ | Real25 | p25 | p75 | CV | Hrs | OT | Annual £ | ×MW | ×all |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2011 | 11 | 15.80 | 23.32 | 12.60 | 18.62 | 5.7 | 44.0 | 7.6 | 34,816 | 2.66 | 1.43 |
| 2014 | 9 | 16.70 | 23.09 | 12.61 | 19.91 | 7.1 | 47.3 | 10.8 | 40,245 | 2.65 | 1.45 |
| 2017 | 10 | 17.14 | 22.87 | 12.42 | 20.92 | 7.3 | 45.0 | 7.5 | 37,335 | 2.29 | 1.38 |
| 2018 | 5 | 13.08 (outlier) | 17.07 | 11.11 | – | 11 | 40.0 | – | – | 1.67 | 1.03 |
| 2019 | 10 | 17.92 | 22.93 | 14.36 | 21.69 | 6.6 | 43.9 | 8.1 | 44,344 | 2.18 | 1.36 |
| 2021 | 15 | 20.22 | 25.22 | 16.39 | 24.13 | 5.0 | 45.2 | 10.5 | 47,993 | 2.27 | 1.44 |
| 2022 | 15 | 20.95 | 24.24 | 17.07 | 25.05 | 5.5 | 45.4 | 10.0 | 49,570 | 2.21 | 1.42 |
| 2023 | 10 | 24.12 | 25.89 | 19.65 | 31.01 | 7.7 | 45.7 | 9.1 | 50,164 | 2.31 | 1.51 |
| 2024 | 13 | 24.30 | 25.31 | 19.92 | 30.56 | 6.6 | 42.4 | 5.9 | 52,930 | 2.12 | 1.43 |
| 2025 | 15 | 24.11 | 24.11 | 18.93 | 30.76 | 5.3 | 41.9 | 6.6 | 54,613 | 1.97 | 1.35 |

What the table shows:
- Hourly real pay is flat at about £24–25.
- The real change is **hours**: 45–46 h falling to 42 h, with overtime down 4 h/week. This fits Network Rail rostering reform and overtime control.
- Annual pay rose 14% nominal in 2021–25, against +27% for the all-employee median, so it lagged.

### Rail construction and maintenance operatives (8143 → 8153)

| Year | Jobs k | Median £ | Real25 | p10 | p25 | p75 | CV | ×MW | p10 ×MW | ×all |
|---|---|---|---|---|---|---|---|---|---|---|
| 2011 | 13 | 12.64 | 18.66 | 9.04 | 10.81 | 15.11 | 4.3 | 2.13 | 1.52 | 1.14 |
| 2012 | 12 | 18.53 (outlier) | 26.61 | 9.62 | 13.58 | 22.97 | 7.4 | 3.05 | 1.58 | 1.65 |
| 2014 | 14 | 15.03 | 20.78 | 9.11 | 12.33 | 19.12 | 5.9 | 2.38 | 1.44 | 1.30 |
| 2016 | 12 | 14.40 | 19.71 | 8.68 | 11.02 | 16.51 | 5.9 | 2.00 | 1.21 | 1.19 |
| 2017 | 7 | 12.02 | 16.04 | – | 9.92 | – | 11 | 1.60 | – | 0.97 |
| 2019 | 6 | 13.54 | 17.33 | – | 11.27 | – | 7.9 | 1.65 | – | 1.02 |
| 2021 | 13 | 15.63 | 19.50 | 10.75 | 12.73 | 18.45 | 5.3 | 1.75 | 1.21 | 1.11 |
| 2022 | 12 | 18.40 | 21.29 | – | 14.61 | 21.97 | 6.7 | 1.94 | – | 1.25 |
| 2023 | 9 | 20.11 | 21.58 | 10.49 | 12.90 | 25.84 | 13 | 1.93 | 1.01 | 1.26 |
| 2024 | 10 | 18.48 | 19.25 | 12.82 | 13.58 | 23.01 | 10 | 1.62 | 1.12 | 1.08 |
| 2025 | 13 | 20.39 | 20.39 | 13.84 | 15.48 | 24.06 | 6.6 | 1.67 | 1.13 | 1.14 |

What the table shows:
- Single years swing by ±20%, so treat this as noise around a flat-to-falling trend.
- ASHE jobs halved over 2016–17 (12k → 5–7k) and recovered to 13k in 2021 under SOC 2020. That looks like a **coding or sample artefact**, possibly track work coded elsewhere, more than a real halving.
- In 2023–25 the bottom (p10, p25) sits only 1.0–1.3× the minimum wage, so part of this group is a minimum-wage-adjacent labour market.

## 3. Revealed evidence beyond ASHE

### 3a. ORR: trains pre-cancelled because no train crew was available (Table 3128)

ORR Table 3128 counts trains pre-cancelled ("P-coded") because train crew, rolling stock or Network Rail resources were not available. I aggregated it by financial year for GB, scoring full cancellations as 1 and part cancellations as 0.5:

| Financial year | Periods | Crew P-codes per 1,000 trains planned | Crew P-codes as % of all cancellations | Rolling stock per 1,000 | All cancellations % |
|---|---|---|---|---|---|
| 2022-23 (P11–13 only) | 3 | 3.01 | 8.5 | 0.89 | 3.54 |
| 2023-24 | 13 | **4.14** | **9.9** | 0.27 | 4.18 |
| 2024-25 | 13 | 3.77 | 8.5 | 0.07 | 4.45 |
| 2025-26 | 13 | **0.27** | 0.7 | 0.07 | 3.58 |
| 2026-27 (P1–6) | 6 | 0.12 | 0.3 | 0.88 | 4.54 |

- **The problem was concentrated in a few operators.** In crew P-codes per 1,000 trains:
  - TransPennine Express: 153 in 2022-23, 62 in 2023-24.
  - Northern: 20.5 in 2023-24, 23.6 in 2024-25.
  - LNER: 15–17 in 2022-24.
  - ScotRail: 5.8 in 2024-25.
  - Open-access Hull Trains: 53 in 2025-26, after the national problem had gone.
  - Southeastern, South Western Railway, Great Western and Avanti: about 0.
- **Northern's crew P-codes drop from about 2,000–3,600 a period to 0** from 2024-25 Period 11 (Jan–Feb 2025). This followed:
  - the ASLEF pay settlement (September 2024);
  - Northern's three-year rest-day-working agreement with ASLEF (November 2024);
  - a further deal approved in January 2025.
  
  Over the same months Northern's *planned* trains rose (about 65k → 68–77k a period), so the drop is not a timetable cut.
- **Interpretation.** The "driver shortage" in 2022–24 was mostly drivers **withholding voluntary rest-day working and overtime** during the dispute, on rosters that depended on it. Part of it also came from training backlogs after COVID. A structural deficit of trained drivers would not vanish in two periods. The shortage was revealed by cancellations, but it was a bargaining-induced availability shortage.
- **Caveat.** ORR pressed operators in January 2023 to stop P-coding as a substitute for emergency timetables. Some of the decline could be reclassification, either into on-the-day cancellations or into planned timetables. However, *total* cancellations also fell (4.45% → 3.58%) while planned trains rose, which suggests the improvement is real.

### 3b. ORR rail industry finance, 2024-25 (published 25 Nov 2025)

What employers paid:
- Franchised and DfT operators' **staff costs were £4.5bn**, up 6.1% real.
- **FTE was 66,390**, up 4.6% on the year and up 6.6% on 2019-20.
- **Average staff cost per FTE was £67,036**: up 1.5% real on the year, but **down £4,451 (−6.2%) real over five years.**
- Network Rail staff costs were £3.0bn and **cost per FTE was £64,351, up 0.2% real**. Headcount rose 1.1%.

This is the employer-side counterpart of ASHE. Real unit labour cost on the railway fell over 2019–25, which means the strikes recovered lost ground rather than winning a scarcity premium.

### 3c. Census 2021 (repo overlay)

| SOC 2020 | Census workers | Self-employed | Aged 55+ | Under 30 | Young per old |
|---|---|---|---|---|---|
| 8231 train and tram drivers | 22,820 | 0.6% | 25.1% | **6.2%** | **0.25** |
| 6214 rail travel assistants | 18,020 | 1.4% | 20.2% | 22.4% | 1.11 |
| 8234 rail transport operatives | 18,150 | 7.2% | 24.2% | 16.3% | 0.67 |

- Drivers are almost all employees, with 4 workers aged 55+ for every one under 30. This is a genuine replacement-demand problem, but it is slow-moving.
- Sponsored work visa rate is about 0 for all these occupations, so migration is not a hiring channel.

## 4. Causes, per occupation

### Train drivers: mainly bargaining, with supply constraints making the bargaining power credible

1. **One effective employer.** Since 2020, the emergency measures and then national rail contracts have put DfT behind every pay offer at the 14 English contracted operators. ASLEF called this the "catch-22": operators could not offer without DfT approval.
   - Pay was frozen from 2019; the dispute began in spring 2022, with 18 strike days plus overtime bans.
   - It was settled after the July 2024 change of government: **5% (2022-23) + 4.75% (2023-24) + 4.5% (2024-25), about 15% compounded, back-dated and pensionable.** Members accepted by 96.6% (10,971 yes) on an 84% turnout in September 2024.
   - That is about 15% against all-employee median growth of about 27% over 2021–25 and CPIH of about 25% over April 2022–April 2025. It is a partial catch-up, which the ASHE ratios confirm.
   - Source (trade press): https://www.railwaymagazine.co.uk/?p=28097 ; https://www.channel4.com/news/train-drivers-accept-pay-deal-ending-two-year-dispute ; https://www.personneltoday.com/?p=324300
2. **Strike leverage is unusually high.** No substitute can be hired: drivers need a licence under the Train Driving Licences and Certificates Regulations 2010 plus traction and route knowledge for each operator. Each driver absence cancels a train, and union density is near-total. In 2011–19, franchise owners passed RPI-linked multi-year deals through into subsidy and premium bids, which gave the steady +1.4 pp/yr.
3. **Supply pipeline: real, but these are stated sources.**
   - Policy Exchange says training takes about 18 months and costs about £100k per driver. That is stated, and the RDG has not published the figure.
   - NSAR puts the average driver age at 48, with 40% over 50 and about 30% reaching retirement age by 2029. That is a stated industry survey, but it is consistent with Census 2021: 25% aged 55+ and 6% under 30.
   - Final-salary pensions (Railways Pension Scheme) allow retirement around 55.
   - Policy Exchange: https://policyexchange.org.uk/wp-content/uploads/Full-Steam-Ahead-V.Final_.pdf
   - Operators tend to **poach trained drivers** from each other, including open access and freight, rather than train their own. That makes the pool tight in specific depots, not nationally.
   - Revealed regulatory response: DfT cut the **minimum driving age from 20 to 18** in 2025. https://www.gov.uk/government/news/all-aboard-new-proposal-aims-to-attract-more-young-train-drivers ; https://www.railmagazine.com/news/2025/05/07/minimum-age-for-train-drivers-to-be-reduced-from-20-to-18-government-announces
4. **Rest-day working (RDW) as the pressure valve.** Rosters at Northern, TransPennine, LNER and others covered Sundays and training only through voluntary RDW. Overtime bans, and drivers declining RDW (for example on the Euro 2024 final day), turned into cancellations.
   - Northern's November 2024 three-year RDW agreement removed this, and ORR's crew P-codes went to 0 (§3a).
   - Sources: https://www.railmagazine.com/news/2024/11/11/union-agreement-set-to-ease-northern-s-sunday-shortages-after-politicians-question-bosses ; https://www.irishnews.com/news/uk/hundreds-of-trains-cancelled-as-drivers-snub-overtime-to-watch-euro-2024-final-F4JAAJLUGFPTPBPXYL3URFJCGM/
5. **Nationalisation.** Operators are moving into DfT Operator (DFTO) ownership:
   - South Western Railway: May 2025.
   - c2c: July 2025.
   - Greater Anglia: Oct 2025.
   - West Midlands Trains: Feb 2026.
   - Govia Thameslink Railway: May 2026.
   - Chiltern: Sep 2026.
   - Great Western: due Dec 2026.
   - Avanti: due Mar 2027.
   - Great British Railways (GBR) is expected to operate from 2027.
   
   This formalises a **single public employer** that was already effectively in place since 2020. Expect pay to be set through a national framework, closer to public-sector pay review bodies than to a market. A reported ASLEF/GBR "transition pay framework" for 2025–26 is unverified (low-quality source). ScotRail, nationalised in 2022, gave 3.6% for 2025-26.
   - Sources: https://www.gov.uk/government/speeches/transfer-of-chiltern-railways-services-into-public-ownership ; https://www.gov.uk/government/speeches/transfer-of-west-midlands-trains-services-into-public-ownership
6. **Not scarcity in the market-clearing sense.**
   - Real pay ends 2025 where it was in 2019.
   - Relative pay is back to its 2017 level.
   - Real staff cost per FTE at operators is down 6.2% over five years.
   - Crew cancellations disappeared once the dispute ended, not when headcount rose.
   
   A pure scarcity story predicts rising relative pay *and* persistent crew cancellations through 2022–24. We see falling relative pay *with* crew cancellations, which is the signature of a pay freeze producing withheld labour.

### Rail travel assistants: bargaining, and a role that was protected

- **RMT settlements:**
  - 5% for 2022 (Network Rail accepted March 2023; train operators accepted November 2023, with job-security guarantees).
  - Then **4.75% (2023-24) + 4.5% (2024-25)**, accepted by about 99% at train operators in September 2024.
  - These are flat-rate-ish percentage deals, so the cumulative rise from April 2024 to April 2025 at DfT operators is about 9.5%. ASHE shows +13.2%, and the difference is likely mix.
  - Sources: https://itv.com/news/2024-09-25/rmt-rail-workers-vote-overwhelmingly-to-accept-pay-offers ; https://www.railnews.co.uk/news/2023/11/30-breaking-rmt-members-accept-rdg.html
- **Ticket office closures.** In July 2023 the RDG and operators proposed closing most ticket offices in England and moving staff onto concourses as "multi-skilled" station staff.
  - The consultation drew about 750,000 responses, 99% opposed. Transport Focus and London TravelWatch objected.
  - **The plan was withdrawn on 31 Oct 2023.** Station-staff headcount and grades were therefore not cut. The concession at stations went into retaining existing staffing hours.
  - Sources: https://www.transport-network.co.uk/DfT-climbs-down-as-ticket-office-plans-get-red-light/19148 ; https://www.railway-technology.com/news/uk-government-reverses-ticket-office-closure/
- **Guard / conductor role.** Driver-only operation (DOO) was a central RMT dispute in 2016–19 (Southern, Merseyrail, Northern). It largely ended with the second safety-critical person kept. This protects the higher-paid guard and train-manager grades within 6214.
- **Verdict:** the rise is the union catch-up arriving in one ASHE year, plus composition. Strip out 2025 and relative pay was falling over 2021–24 (1.19 → 1.18 the all-employee median, after dipping to 1.15). Pay at 1.86× the minimum wage is "high for a customer-facing role" because the job is safety-critical (guards), unionised and set by the same state employer, not because of a market shortage. There are no shortage signals: 22% of the workforce is under 30, and young per old is 1.11.

### Rail transport operatives and signallers: restructuring under Network Rail

- Network Rail's RMT settlement was 5% (2022) + 4% (2023) plus a no-compulsory-redundancy guarantee, then 4.5% for 2024-25 (88% accept). These ran below all-employee growth.
- Network Rail cost per FTE was +0.2% real in 2024-25.
- Hours fell from 45–46 to about 42 and overtime by about 4 h/week. This is consistent with tighter rostering and control of overtime. Signaller numbers are also slowly being cut by resignalling (rail operating centres replacing manual boxes).
- Verdict: **demand falling / employer cost control**, not scarcity.

### Rail construction and maintenance operatives: easy entry, contractor labour, and the employer cutting tasks

- **Low barrier to entry.** Track workers need a Personal Track Safety (PTS) card, which takes days to get, not months. Much of the work is done by contractors (Amey, VolkerRail, Balfour Beatty and others) and labour agencies, paid by shift. That explains the p10 at only 1.0–1.2× the minimum wage.
- **Network Rail "Modernising Maintenance" (2022–24).** It reduced scheduled maintenance tasks by up to 50% through data and technology, and cut about 1,900 roles through voluntary severance and natural wastage. Network Rail separated it from the March 2023 pay deal and imposed it without union agreement (RMT says so).
  - Sources: https://news.railbusinessdaily.com/report-argues-for-changing-working-arrangements-at-network-rail-as-deal-considered/ ; https://www.rmt.org.uk/about/health-and-safety/health-and-safety-circulars/modernising-maintenance-network-rail250624/
- **The ORR / IDR-Steer review of rail employment costs (Oct 2022)** reportedly found Network Rail maintenance staff paid about 18% above market comparators. That gave the employer a reason to erode the premium, not raise it. I did not verify the figure in the report itself. https://www.orr.gov.uk/media/23740/download
- **Demand is lumpy.** It follows the five-year control-period funding cycles (CP6 2019–24, CP7 2024–29) and enhancement projects, which suits contractors rather than employment that builds bargaining power.
- **Why maintenance falls while drivers and assistants rise:**
  - Drivers and guards are on the passenger-facing critical path. Withdrawing their labour cancels trains immediately and visibly, and no-one else is licensed to do the work.
  - Track work can be rescheduled, contracted out, mechanised or deferred. Its workforce is fragmented across employers with easy entry, and the near-monopsony employer (Network Rail) was actively cutting tasks.
  - Both groups face the same state employer. The difference is **leverage and substitutability**, not market scarcity.

## 5. What specifically

- **Drivers.** The 2025 jump is concentrated in the 14 DfT-contracted English operators, which were frozen from 2019 to 2024. London Underground (TfL), ScotRail, Merseyrail and freight operators settled separately and earlier, which smooths the 8231 aggregate.
  - Average DfT-operator driver salary: about £60k before the deal and about £65–70k after (press and RDG figures, stated). The ASHE 2025 annual median is £76k, including allowances.
  - Shortages were localised to TransPennine, Northern, LNER and ScotRail depots and to open access (Hull Trains). They were not national.
- **Rail travel assistants.** The higher-paid end is guards and train managers. Station and ticket-office staff are in the lower half.
- **Regions.** Northern England operators had the crew-cancellation problem because their rosters relied on voluntary Sunday and rest-day working. 95% of Northern conductors in the North West do not have Sunday in their working week (RAIL, stated).

## 6. Caveats

- **Train drivers 2022 and 2025** use the *gross* hourly median (excl-overtime is suppressed). Gross runs about 1.5–3% higher, so the 2025 ratios are slightly overstated (excl-overtime about 2.13× the all-employee median, not 2.18×).
- **ASHE sizes for these codes are small.** Track workers and rail transport operatives are 5–15k jobs, with CVs up to 13% and individual outlier years (8234 in 2018, 8143 in 2012). The 8143 headcount halving over 2016–17 is likely a coding or sample artefact.
- **The 6214 2025 jump coincides with a 60% jump in sampled jobs.** Do not treat +13% as a pure pay rise.
- **ASHE is April-dated.** Settlements reached in autumn and back-dated appear in the *following* April, so 2024 understates pay and 2025 catches up.
- **P-coding is a reporting practice under regulatory pressure.** Some of the 2025 decline could be reclassification. Total cancellations also fell, which argues against reclassification being the whole story.
- **Stated sources:** £100k and 18 months (Policy Exchange), NSAR age figures, the "18% above market" claim (press coverage of an ORR-commissioned study), and the GBR pay framework (unverified).

## 7. Sources

**Repo / raw data**
- `data/raw/ashe14_<year>/` tables 14.5a, 14.6a, 14.6b, 14.7a, 14.9a and 14.11a (2011–2025)
- `output/census_overlay.csv`

**ORR (revealed)**
- ORR Table 3128, cancellations by operator and P-code: https://dataportal.orr.gov.uk/statistics/performance/p-coded-cancellations/table-3128-cancellations-by-operator-and-p-code-periodic/
- ORR P-coded cancellations page: https://dataportal.orr.gov.uk/statistics/performance/p-coded-cancellations/
- ORR Rail industry finance (UK) 2024-25: https://dataportal.orr.gov.uk/media/ptafpcco/uk-rail-industry-finance-2425.pdf
- ORR January 2023 letter on P-coding: https://www.orr.gov.uk/media/24003/download
- ORR / IDR-Steer Review of rail industry employment costs (2022): https://www.orr.gov.uk/media/23740/download

**Government / regulatory change**
- Public ownership transfers: https://www.gov.uk/government/speeches/transfer-of-chiltern-railways-services-into-public-ownership ; https://www.gov.uk/government/speeches/transfer-of-west-midlands-trains-services-into-public-ownership ; https://www.gov.uk/government/speeches/transfer-of-greater-anglias-services-into-public-ownership
- Minimum driver age: https://www.gov.uk/government/news/all-aboard-new-proposal-aims-to-attract-more-young-train-drivers

**Pay settlements (trade press)**
- ASLEF: https://www.railwaymagazine.co.uk/?p=28097 ; https://www.channel4.com/news/train-drivers-accept-pay-deal-ending-two-year-dispute ; https://tothetrains.uk/aslef-pay-increase-2024/
- RMT: https://itv.com/news/2024-09-25/rmt-rail-workers-vote-overwhelmingly-to-accept-pay-offers ; https://www.railnews.co.uk/news/2023/11/30-breaking-rmt-members-accept-rdg.html ; https://itv.com/news/2023-03-20/striking-rail-workers-vote-to-accept-pay-deal

**Ticket offices**
- https://www.transport-network.co.uk/DfT-climbs-down-as-ticket-office-plans-get-red-light/19148 ; https://www.railway-technology.com/news/uk-government-reverses-ticket-office-closure/

**Rest-day working**
- https://www.railmagazine.com/news/2024/11/11/union-agreement-set-to-ease-northern-s-sunday-shortages-after-politicians-question-bosses ; https://www.railmagazine.com/research-hub/comment/2024/11/14/opinion-rest-day-agreements-to-get-northern-back-on-track

**Network Rail maintenance**
- https://news.railbusinessdaily.com/report-argues-for-changing-working-arrangements-at-network-rail-as-deal-considered/ ; https://www.rmt.org.uk/about/health-and-safety/health-and-safety-circulars/modernising-maintenance-network-rail250624/

**Stated / pipeline**
- Policy Exchange "Full Steam Ahead": https://policyexchange.org.uk/wp-content/uploads/Full-Steam-Ahead-V.Final_.pdf
- City AM on driver shortage: https://www.cityam.com/?p=2262940
