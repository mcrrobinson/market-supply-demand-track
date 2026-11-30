# Engineering and production/manufacturing: why (and whether) pay rose

Scope: SOC 212x engineering professionals, 311x science/engineering technicians (excl. 3114 building), 52xx skilled metal/vehicle trades (excl. 524x electrical trades), 81xx process/plant/assembly operatives (excl. construction operatives 814x SOC2010 / 815x SOC2020). "Rel" = real (CPIH) median hourly pay growth minus all-employee growth, pp/yr. Pay is ASHE 14.6a hourly excl. overtime, two-year averages at each end, same as `analysis/real_pay.py`. Scratch scripts: `scratchpad/engineering/series.py`, `field.py` (not in repo).

## Summary

- **The premise only partly holds, and the field-level picture is weak.** With the broad definition above and total-paid-hours weights, the field's real pay grew about as fast as all employees in 2011–19 (−0.01 pp/yr) and slightly faster in 2021–25 (+0.20). Total paid hours grew *more slowly* than average in both windows (−0.60, −1.98 %/yr). In 2021–25 the whole pay gain is composition (+0.43): headcount moved towards higher-paid engineer roles while like-for-like pay fell (−0.23). If another notebook shows the field rising in both windows, check its definition. It probably uses a narrower set or an unweighted list of winners.
- **What rose was the bottom of the field, not the engineers.** In 2021–25 operatives (81xx) gained +1.06 pp/yr and engineering professionals lost −1.61 pp/yr. Every operative "winner" (food, assemblers, inspectors, process ops n.e.c., production supervisors, vehicle technicians, water operatives) held a near-constant ratio to the NLW (1.1–1.45x) from 2021 to 2025. Their relative rise is the NLW (+37% nominal) outrunning the all-employee median (+27%), plus spillover. It is not evidence of a manufacturing demand boom.
- **The "professional engineers up, technicians down" split is real only in 2011–19, and only for 2127 production/process (+0.48) and 2123 electrical (+0.64).** Even then, mechanical (−1.34), design/dev (−0.46) and n.e.c. (−0.04) fell back. In 2021–25 every continuous engineering-professional code lost ground (−0.46 to −1.83) apart from 2122 mechanical (+0.39), which fails continuity: jobs 31k→70k with a pay jump at the break. The engineer premium over the all-employee median has been falling steadily since about 2015, e.g. 2129 went from 169% (2015) to 134% (2025).
- **Technicians are the clearest losers. Headcount rose and pay fell.** QA technicians fell from 114% of the all-employee median to 95% (jobs 23k→46k), planning/process technicians from 115% to 102% (33k→57k), and electrical/electronics technicians from 130% to 106%. This is a quantity-up, price-down "oversupply / easy entry" pattern, consistent with internal promotion or relabelling from operatives, not a shortage. The pay gap between QA technicians and food operatives shrank from 1.68x to 1.26x.
- **External shortage claims (EngineeringUK, IET, Gatsby, MAC TSL shortlist) are not matched by revealed pay** for engineers or technicians. Two pockets fit a genuine scarcity story: chemical process operatives in 2011–19 (+2.46 pp/yr, but headcount −5.4%/yr, so supply leaving or composition) and vehicle technicians' p75 in 2021–25 (+1.44, consistent with but not proof of an EV skills premium). Water operatives (+0.58) are too small a sample to attribute to AMP8.

## Data findings (repo data)

### Window results by occupation (from `output/real_pay_*.csv`)

| Code | Occupation | 2011–19 rel | hours rel | quadrant | 2021–25 rel | p75 rel | hours rel | quadrant | Long 2011–25 rel |
|---|---|---|---|---|---|---|---|---|---|
| 2122 | Mechanical engineers | −1.34 | −4.20 | demand falling | +0.39* | n/a | +16.42* | demand growing* | – |
| 2123 | Electrical engineers | **+0.64** | −0.19 | supply leaving | −0.46 | −0.45 | −1.85 | demand falling | – (break) |
| 2126 (10) | Design & development engs | −0.46 | +1.69 | oversupply | – | | | | – |
| 2127 (10) / 2125 (20) | Production & process engs | **+0.48** | +1.90 | demand growing | −1.56 | −1.06 | −4.39 | demand falling | – |
| 2127 (20) | Eng. project managers | – | | | −1.22 | −0.19 | −4.35 | demand falling | – |
| 2129 | Engineering profs n.e.c. | −0.04 | +2.72 | oversupply | −1.62 | −0.79 | +8.85 | oversupply | – (break) |
| 2121 | Civil engineers (ref.) | +0.28 | +0.11 | demand growing | −1.83 | 0.01 | −1.31 | demand falling | – |
| 3112 | Electrical/electronics techs | – | | | −3.20 | n/a | +7.31 | oversupply | **−1.39** |
| 3113 | Engineering technicians | −0.97 | −1.13 | demand falling | +0.07 | +0.02 | +7.39 | demand growing | −0.58 |
| 3115 | QA technicians | −1.01 | +4.62 | oversupply | −1.87 | +2.15 | +13.04 | oversupply | **−1.38** |
| 3116 | Planning/process/prod techs | −0.70 | +0.45 | oversupply | −1.60 | −1.57 | +2.44 | oversupply | **−1.15** |
| 3119 | Sci/eng/prod techs n.e.c. | −0.70 | +1.02 | oversupply | +0.57 | +0.76 | −4.94 | supply leaving | −0.59 |
| 5223 | Metal working fitters | +0.41 | −0.48 | supply leaving | −0.18 | +0.61 | −9.60 | demand falling | −0.21 |
| 5224 | Precision instrument makers | −2.89 | −3.35 | demand falling | −0.61 | | −6.45 | demand falling | **−1.46** |
| 5231 | Vehicle techs/mechanics | −0.21 | +2.31 | oversupply | **+0.64** | **+1.44** | +1.19 | demand growing | – |
| 8111 | Food/drink process ops | +0.67 | −2.02 | supply leaving | **+1.07** (p75 basis) | +1.07 | −1.16 | supply leaving | +0.79 |
| 8114 (10) | Chemical process ops | **+2.46** | −5.74 | supply leaving | (8113 in 2020: +0.17) | | −0.68 | supply leaving | – |
| 8131 (10) / 8141 (20) | Assemblers, electrical | +0.93 | −4.85 | supply leaving | +0.76 | +0.76 | −10.34 | supply leaving | – |
| 8132 (10) / 8142 (20) | Assemblers, vehicles/metal | −0.40 | −3.24 | demand falling | **+1.23** | −2.81 | +1.42 | demand growing | – |
| 8119 (20) | Process operatives n.e.c. | | | | +0.82 | | +1.98 | demand growing | – |
| 8134 (20) | Water/sewerage plant ops | | | | +0.58 | n/a | +2.88 | demand growing | – |
| 8143 (20) | Routine inspectors/testers | | | | +1.18 | +1.75 | −0.83 | supply leaving | – |
| 8160 (20) | Production supervisors | | | | +1.24 | | −0.09 | supply leaving | – |

*Fails the continuity check (`output/continuity_check.csv`: 2122 "pay jumps at break"). 2123 and 2129 show "headcount jumps at break", and 2126/2127/8141/8142 were renamed. Note that SOC 2020 renumbered several codes: 2125 = production & process engineers, 2126 = aerospace, 2127 = project managers/engineers, 8113 = chemical, 8114 = plastics, 8141/8142 = assemblers. All visa rates are 0–7 per 1,000 jobs, below the repo's material-channel threshold of 10. None is flagged `migration_substitute` in 2021–25. 2122 and 2126 were flagged in 2011–19.

### Field aggregate and composition (total-paid-hours weighted, codes with pay at both ends)

| Group | 2011–19 pay rel | within (fixed wts) | composition | hours rel | 2021–25 pay rel | within | composition | hours rel | hours share 2025 |
|---|---|---|---|---|---|---|---|---|---|
| Engineers 212x | −0.17 | −0.15 | −0.02 | +1.23 | **−1.61** | −1.30 | −0.31 | +1.61 | 23% |
| Technicians 311x | **−1.01** | −0.89 | −0.12 | +0.59 | +0.16 | −0.14 | +0.29 | +0.98 | 21% |
| Metal/vehicle trades 52xx | −0.12 | 0.00 | −0.12 | −1.11 | +0.09 | −0.01 | +0.10 | −4.70 | 30% |
| Operatives 81xx | −0.01 | +0.06 | −0.07 | −1.79 | **+1.06** | +0.93 | +0.13 | −3.99 | 25% |
| **Field** | −0.01 | −0.17 | +0.16 | −0.60 | +0.20 | −0.23 | +0.43 | −1.98 | 100% |

All-employee benchmarks: real median +0.45%/yr and hours +1.31%/yr (2011–19); +1.01 and +1.24 (2021–25). Unweighted means across codes are negative in both windows (2011–19 −0.28; 2021–25 −0.09). Quadrant counts in 2021–25: 13 supply leaving, 8 demand falling, 7 demand growing, 7 oversupply.

### Year by year: median as % of all-employee median (ASHE 14.6a)

| Code | 2011 | 2013 | 2015 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2122 mech eng | 177 | 182 | 180 | 170 | 169 | 154 | 146 | 139 | 138 | 144 | 143 | 137 |
| 2123 elec eng | 180 | 178 | 184 | 182 | **193** | 182 | 171 | 174 | 174 | 172 | 172 | 171 |
| 2127/2125 prod & proc eng | 149 | 155 | 161 | 156 | 157 | 155 | 145 | 143 | 140 | 136 | 136 | 134 |
| 2129 eng n.e.c. | 156 | 165 | 169 | 164 | 161 | 155 | 152 | 142 | 139 | 142 | 133 | 134 |
| 2126 (20) aerospace | | | | | | | | 156 | 155 | 158 | 157 | 163 (6k jobs) |
| 3112 elec techs | 130 | 122 | 122 | 126 | 117 | 125 | 113 | 121 | 117 | 120 | 110 | 106 |
| 3113 eng techs | 133 | 135 | 138 | 130 | 128 | 122 | 122 | 121 | 127 | 128 | 125 | 123 |
| 3115 QA techs | 114 | 109 | 110 | 103 | 104 | 103 | 101 | 99 | 97 | 94 | 90 | 95 |
| 3116 planning techs | 115 | 116 | 124 | 125 | 113 | 110 | 108 | 108 | 104 | 105 | 100 | 102 |
| 5223 metal fitters | 107 | 106 | 110 | 109 | 111 | 109 | 102 | 104 | 105 | 105 | 104 | 104 |
| 5224 precision instr. | 119 | 108 | 106 | 97 | 97 | 93 | 93 | | | | | |
| 5231 vehicle techs | 96 | 94 | 94 | 96 | 96 | 94 | 88 | 90 | 94 | 93 | 93 | 95 |
| 8111 food ops | 68 | 68 | 67 | 69 | 71 | 71 | 71 | 71 | 73 | 74 | 75 | 75 |
| 8114 (10) chemical ops | 82 | 91 | 94 | 99 | 104 | 100 | 102 | | | | | |
| 8132/8142 vehicle assemblers | 118 | 120 | 121 | 124 | 125 | 105 | 106 | 78 | 88 | **95** | 89 | 83 |
| 8141 elec assemblers (20) | | | | | | | | 72 | 79 | 80 | 78 | 79 |
| 8134 water ops (20) | | | | | | | | 95 | 99 | 93 | 99 | 98 |
| 8160 prod supervisors (20) | | | | | | | | 91 | 95 | 100 | 96 | 97 |

How the series moved:
- **Engineers' decline is steady, not spiky.** The premium peaked in 2015–18 and eroded almost every year after. Electrical engineers are the most resilient at about 171–174% since 2021. The 2018 peak at 193% is a single-year spike.
- **The vehicle assemblers' 2021–25 rise is spiky.** It jumps in 2022–23 (88→95), then falls back to 83. Jobs swing 26k→46k→31k→48k, so the +1.23 window figure is noisy and the p75 fell (−2.81).
- **Vehicle technicians' 2021–25 rise is partly recovery from the 2020–21 Covid dip** (88–90 against 94–96 before Covid). The p75 is more convincing: 72%→77% of the all-employee p75, the highest in the series.

### The NLW test: operative medians as a multiple of the adult minimum wage

| Code | 2011 | 2019 | 2021 | 2025 |
|---|---|---|---|---|
| 8111 food ops | 1.26 | 1.14 | 1.12 | 1.10 |
| 8131/8141 elec assemblers | 1.43 | 1.28 | 1.14 | 1.16 |
| 8142 vehicle assemblers (20) | | | 1.24 | 1.22 |
| 8119 process ops n.e.c. | | | 1.23 | 1.18 |
| 8143 inspectors/testers | | | 1.43 | 1.38 |
| 8160 prod supervisors | | | 1.43 | 1.42 |
| 5231 vehicle techs | 1.79 | 1.51 | 1.42 | 1.39 |
| 8134 water ops | | | 1.50 | 1.43 |
| 8114 (10) chemical ops | 1.52 | **1.61** | | |

Minimum wage (April): £5.93 (2011), £8.21 (2019), £8.91 (2021), £12.21 (2025). The NLW rose 37% from 2021 to 2025 while the all-employee median rose 27% (£14.06→£17.90). Any occupation pinned at a fixed multiple of the floor therefore "beats" the average by about 2 pp/yr nominal. Every 2021–25 operative winner kept or *lost* ground against the NLW. The repo's p75 basis for 8111 (p75 at least £2 above the NLW) still shows +1.07, but the p75 is only about £16, close enough for spillovers to reach it. **Chemical process operatives in 2011–19 are the only operative group that clearly outran the floor** (1.52→1.61x). The same group shed 37% of its jobs (35k→22k), so loss of low-paid roles from a shrinking sector is a likely explanation.

### Compression ratios (median to median)

| Ratio | 2011 | 2019 | 2021 | 2025 |
|---|---|---|---|---|
| Eng n.e.c. (2129) / eng technicians (3113) | 1.17 | 1.27 | 1.17 | 1.09 |
| Eng technicians (3113) / food ops (8111) | 1.96 | 1.72 | 1.71 | 1.63 |
| QA techs (3115) / food ops (8111) | 1.68 | 1.45 | 1.40 | 1.26 |
| Prod & proc engs / metal fitters (5223) | 1.39 | 1.43 | 1.38 | 1.29 |

Headcount (ASHE jobs, k): 2129 130→178 (2011–20); 2126 design 67→95; QA 23→32→46 (2025); planning techs 33→45→57; metal fitters 290→316 (2019) then 313→236 (2021–25); 5231 103→136 (2019), 92→107 (2021–25). The fitter and operative pay gains in 2021–25 sit beside shrinking headcount, i.e. "supply leaving". Census 2021 (`census_overlay.csv`) puts 27% of metal working fitters aged 55+ (young-per-old 0.82), 28% of setters (0.65), 30% of precision instrument makers (0.67) and 29% of electrical assemblers (0.62). All are flagged `ageing`. Engineers sit at 18–22% aged 55+ and technicians at 16–23%. Self-employment is low (2–16%), except vehicle technicians (21%) and civil engineers (20%).

## Causes (external evidence; what sources claim, not repo-verified)

1. **Minimum-wage push at the operative level (best supported by repo data).** The LPC-commissioned IDR study found successive above-inflation NLW rises compressed pay structures for hourly-paid staff. The FDF told the LPC the 2024 rise would "impact pay differentials". These sources match the near-constant NLW multiples above. [IDR for LPC 2020](https://assets.publishing.service.gov.uk/government/uploads/system/uploads/attachment_data/file/942440/IDR_Study_of_impact_of_future_targets_for_the_NLW_FINAL_8_Dec_20.pdf); [FDF response to LPC 2023](https://www.fdf.org.uk/globalassets/consultation-responses/fdf-response-low-pay-commission-consultation-2023.pdf)
2. **EU worker exit from food manufacturing (supply leaving).** FDF-linked 2017 research put EU nationals at up to 117k workers, nearly one-third of the sector's workforce. Food and drink vacancy rates were 6.3 per 100 in Q2 2022, above the economy average (FSA, citing FDF). This is consistent with 8111 rising 2011–25 while hours fell. [FSA labour shortages research](https://www.food.gov.uk/research/impact-of-labour-shortages-labour-shortages-in-uk-food-systems); [Food Manufacture 2017](https://www.foodmanufacture.co.uk/Article/2017/08/25/Half-of-food-and-drink-EU-workers-consider-leaving-UK)
3. **Apprenticeship collapse after the levy (supply constraint, claimed).** EngineeringUK puts engineering and manufacturing technology apprenticeship starts at −34% (75,020 in 2016/17 to 49,060 in 2021/22), with the fall concentrated at Level 2. Make UK claims −40% over nine years. Repo tension: fewer intermediate entrants should raise technician and fitter pay, but technician pay fell and headcount rose. Either employers filled the roles by internal promotion and relabelling, or the binding shortage is in specific skills that a 4-digit median cannot see. [EngineeringUK Fit for the Future](https://engineeringuk.com/research-and-insights/our-research-reports/fit-for-the-future-executive-summary); [IMechE](https://www.imeche.org/news/news-article/engineering-and-manufacturing-technology-apprenticeship-starts-fall-34-in-9-years); [Process Engineering / Make UK](https://processengineering.co.uk/article/2098761/apprenticeships-plunge-as-levy-pot-swells-says-make-uk)
4. **Ageing and retirement (supply, claimed and partly repo-supported).** ECITB's 2018 projection says about 20% of the engineering construction workforce will be retired or near retirement by 2026, and the RAEng cites hundreds of thousands of replacement roles. Census 2021 confirms the skilled metal trades and assemblers skew old. Those groups' pay is flat to slightly up while headcount shrinks, which reads as slow decline rather than a bidding war. [ECITB](https://www.ecitb.org.uk/wp-content/uploads/2018/12/EC03-ECITB-ET-Report-FINAL-23.01.18.pdf); [RAEng](https://raeng.org.uk/policy-and-resources/education-policy/education-and-skills-policy)
5. **Weak demand in the core manufacturing base (demand falling).** UK vehicle production was 764,715 units in 2025, down 15.5% and the lowest since the early 1950s, hit by the JLR cyberattack and tariffs. Electrified models reached a record 41.7% share. This fits the 8142 spike-and-fall and the shrinking fitters and setters. [Automotive Logistics / SMMT](https://www.automotivelogistics.media/vehicle-logistics/uk-vehicle-production-in-2025-lowest-since-1950s-amid-jlr-cyberattack-and-new-tariffs-smmt-chief-optimistic-for-recovery-in-2026/2596257); [Automotive World](https://www.automotiveworld.com/news/smmt-uk-vehicle-production-hit-73-year-low-in-2025/)
6. **Defence, nuclear and water capex (demand, mostly too recent for the data).** Defence spending goes to 2.5% of GDP from April 2027, announced February 2025 (£13.4bn/yr extra). BAE was hiring 2,400+ early-career staff in 2025. Sizewell C reached FID in July 2025 at about £38bn, with about 10k peak jobs. AMP8 is £104bn for 2025–30, and EU Skills says water needs 43,700 extra workers by 2030 (+36%). All of these start in or after the 2024–25 endpoint, so they cannot explain 2021–25 pay. They are a forward-looking hypothesis to retest when the 2026 ASHE is out. The only pre-2025 project in this group is Hinkley Point C, which mostly pulls construction and civil roles, outside this field. [gov.uk defence](https://www.gov.uk/government/news/prime-minister-sets-out-biggest-sustained-increase-in-defence-spending-since-the-cold-war-protecting-british-people-in-new-era-for-national-security); [Sizewell C FID](https://www.gov.uk/government/news/sizewell-c-gets-green-light-with-final-investment-decision); [Water UK PR24](https://water.org.uk/investing-future/ps104bn-investment-plan/pr24-explained); [Marshalls citing EU Skills](https://www.marshalls.co.uk/water-management/blog/why-the-construction-skills-gap-threatens-amp8)
7. **Visa reliance and the 2025 skill-threshold change.** From 22 July 2025 the Skilled Worker route moved to RQF6+. RQF3–5 technician roles survive only via the interim Temporary Shortage List (CoS to 31 Dec 2026). The MAC's Stage 1 TSL review (Oct 2025) shortlisted engineering and electrical/electronics technicians, and the reported Stage 2 outcome keeps only 28 occupations. Repo visa rates for these codes are low (0–7 per 1,000), so migration has not been a material hiring channel to date. Losing it would matter at the margin for 3112 and 3113 (rates 3.3 and 2.9). [MAC TSL Stage 1](https://www.gov.uk/government/publications/temporary-shortage-list-stage-1-report/letter-to-the-home-secretary-on-the-temporary-shortage-list-stage-1-report-accessible); [DAC Beachcroft summary](https://www.dacbeachcroft.com/en/what-we-think/the-migration-advisory-committees-publishes-its-review-of-the-temporary-shortage-list); [Paragon Law, 28 occupations](https://www.paragonlaw.co.uk/resources/temporary-shortage-list-update-28-occupations-recommended-by-mac)
8. **Why technicians compress (interpretation).** Technicians are squeezed from both sides. From below, the NLW lifts operatives. From above, there is no parallel force, and the large headcount growth in QA and planning technicians (2–4x the all-employee rate) suggests elastic internal supply: operatives promoted or relabelled into "technician" titles, often at lower pay than the incumbents, which drags the median down. Gatsby and Burning Glass (Dec 2025) say more than one in three industrial-strategy technician roles face severe shortages and call for pay and progression benchmarks. That is a stated-shortage claim the ASHE medians here do not corroborate. [Burning Glass Institute / Gatsby](https://www.burningglassinstitute.org/research/mind-the-technician-gap-why-the-uk-lacks-the-skilled-workforce-to-deliver-its-industrial-strategy); [Gatsby PDF](https://www.gatsby.org.uk/app/uploads/sites/2/2025/12/mind-the-technician-gap-december-2025.pdf)

## What specifically

- **Roles with a revealed premium (repo):** 2123 electrical engineers in 2011–19 (+0.64, p75 +1.61, flat headcount, i.e. supply-constrained), holding about 171% of the median since 2021. 2127 production and process engineers in 2011–19 (+0.48, hours +1.9, the field's only clean "demand growing" professional). Chemical process operatives in 2011–19 (+2.46, shrinking). Vehicle technicians' upper tail in 2021–25 (p75 +1.44). Aerospace engineers (SOC 2020 2126) reached 163% in 2025, but on a collapsing sample (25k→6k jobs). That figure is untrustworthy.
- **Stated-shortage sources (flag as surveys/advocacy):** IET 2023 Skills for a Digital Future survey: 54% of engineering employers report external technical-skills problems, and 50% of those expecting AI to matter lack the skills ([IET](https://www.theiet.org/media/11063/iet-skills-for-a-digital-future-summary.pdf)). EngineeringUK briefing to the MAC (May 2025) ([PDF](https://www.engineeringuk.com/media/022h43bg/briefing-to-the-migration-advisory-committee-engineeringuk-may-2025.pdf)). These are vacancy and difficulty measures, which MAC 2019 found barely track pay. Electrical, electronics and digital/controls skills recur in all of them, and electrical engineers are also the most resilient code in the repo. That is the closest convergence of stated and revealed evidence.
- **Vehicle technicians and EV:** The IMI says about 24% of technicians (≈58,800) were EV-qualified at Q3 2025, that training has stalled, and it projects a 44k shortfall of EV-qualified technicians by the mid-2030s ([Fleet World](https://fleetworld.co.uk/only-quarter-of-uk-technicians-qualified-to-work-on-electric-vehicles/); [Transport & Energy](https://transportandenergy.com/2026/06/11/imi-data-shows-ev-training-stalling/)). Repo data: the median gain (+0.64) is largely Covid-dip recovery, while the p75 rise (72%→77% of the all-employee p75, highest on record) is consistent with a premium for higher-skilled (diagnostic or EV) technicians. ASHE cannot separate EV-qualified workers. Garage service prices tracked earnings (`cpi_price_vs_earnings_long` = 0.01), so there is no sign of a price squeeze passing through to customers.
- **Water operatives and AMP8:** +0.58 pp/yr with hours +2.9, but jobs swing 7k→14k→11k→10k→14k, the p75 is suppressed in 2021, and the median fell from 1.50x to 1.43x the NLW. AMP8 began in April 2025, so at most one year of it is in the data. Verdict: not yet attributable to AMP8. It is a candidate to watch in 2026–27.

## Contrast cases (did not rise)

- **QA technicians (3115):** median 114%→95% of the all-employee median from 2011 to 2025, jobs doubled, long rel −1.38. The 2025 p75 jump (+2.15 in 2021–25) is one year (74.6→81.9) and may be a sample effect.
- **Planning/process/production technicians (3116):** 115%→102%, jobs +73%, long −1.15. The 2015–17 peak (124–125%) was followed by a step down in 2018.
- **Electrical/electronics technicians (3112):** 130%→106%, long −1.39. Their 2021–25 rel of −3.20 is the worst in the field, despite being on the MAC TSL shortlist. The sample is small (10–16k).
- **Engineering technicians (3113):** 133%→123%. Flat since 2021 (+0.07) while jobs went 67k→94k (+7.4%/yr hours), so price is holding against a large quantity rise. That makes it the one technician code with a mild demand-growing signal.
- **Precision instrument makers (5224):** 119%→93%, demand falling, 30% aged 55+. A declining trade, not a scarce one.
- **Metal working fitters (5223):** about 104–110% throughout. 2021–25 jobs −9.6%/yr relative. Old workforce, but no pay response, which suggests contraction rather than shortage.
- **Professional engineers in 2021–25:** production/process −1.56, project engineers −1.22, n.e.c. −1.62, civil −1.83. Real pay roughly flat to slightly down against +1.0%/yr for all employees.

## Caveats

- **SOC 2020 recoding hits engineering hardest.** 2122 has a pay jump at the break. 2123 (jobs ×1.96) and 2129 (×0.71) have headcount jumps. 2126 (design & development → aerospace), 2127 (production & process → project managers) and the 814x/813x/811x renumbering redefine those codes. Only 3112, 3113, 3115, 3116, 3119, 5221–5224, 5232 and 8111 pass continuity and appear in the long window. 2122 SOC 2020 (+0.39, hours +16.4) is recoding noise: jobs 31k→70k, with 2025 alone jumping 42k→70k.
- **Composition effects.** Within-code medians move when low-paid jobs leave a shrinking code (likely for 8114 and 5223) or when new low-paid entrants are relabelled into a growing one (likely for 3115 and 3116).
- **Small samples.** 2124, 2126 (2020), 3112, 5224, 8134, 8113 and 8119 sit at 6–20k jobs. Their p75 is often suppressed (CV>10%), and the vehicle assembler series swings ±50% year to year.
- **2020–21 Covid/furlough distortion.** This affects hours and pay in 2020 and the 2021 base year. Vehicle techs and assemblers start the SOC 2020 window from a depressed level.
- **Medians only.** The data cannot show discipline-level premia (e.g. controls, EV or nuclear-qualified roles) inside a 4-digit code. External skill-specific claims are therefore untested here.
- **Field definition.** The aggregate depends on the definition used (here broad 212x/311x/52xx/81xx). Hours weighting and the exclusion of construction-oriented codes change the sign of the hours result relative to any narrower framing.

## Sources

- Repo: `output/real_pay_long.csv`, `real_pay_soc2010.csv`, `real_pay_soc2020.csv`, `continuity_check.csv`, `census_overlay.csv`; ONS ASHE Table 14.6a/14.6b/14.9a 2011–2025 in `data/raw/ashe14_*`.
- EngineeringUK, Fit for the Future: https://engineeringuk.com/research-and-insights/our-research-reports/fit-for-the-future-executive-summary
- IMechE on −34% starts: https://www.imeche.org/news/news-article/engineering-and-manufacturing-technology-apprenticeship-starts-fall-34-in-9-years
- Make UK apprenticeships (via Process Engineering): https://processengineering.co.uk/article/2098761/apprenticeships-plunge-as-levy-pot-swells-says-make-uk
- EngineeringUK briefing to MAC, May 2025: https://www.engineeringuk.com/media/022h43bg/briefing-to-the-migration-advisory-committee-engineeringuk-may-2025.pdf
- IET Skills for a Digital Future 2023 (survey, stated): https://www.theiet.org/media/11063/iet-skills-for-a-digital-future-summary.pdf
- Gatsby / Burning Glass, Mind the Technician Gap (Dec 2025): https://www.gatsby.org.uk/app/uploads/sites/2/2025/12/mind-the-technician-gap-december-2025.pdf ; https://www.burningglassinstitute.org/research/mind-the-technician-gap-why-the-uk-lacks-the-skilled-workforce-to-deliver-its-industrial-strategy
- ECITB workforce report 2018: https://www.ecitb.org.uk/wp-content/uploads/2018/12/EC03-ECITB-ET-Report-FINAL-23.01.18.pdf
- RAEng education and skills policy: https://raeng.org.uk/policy-and-resources/education-policy/education-and-skills-policy
- IDR for LPC, NLW impacts (2020): https://assets.publishing.service.gov.uk/government/uploads/system/uploads/attachment_data/file/942440/IDR_Study_of_impact_of_future_targets_for_the_NLW_FINAL_8_Dec_20.pdf
- FDF response to LPC 2023: https://www.fdf.org.uk/globalassets/consultation-responses/fdf-response-low-pay-commission-consultation-2023.pdf
- FSA, labour shortages in UK food systems: https://www.food.gov.uk/research/impact-of-labour-shortages-labour-shortages-in-uk-food-systems
- Food Manufacture, EU workers 2017: https://www.foodmanufacture.co.uk/Article/2017/08/25/Half-of-food-and-drink-EU-workers-consider-leaving-UK
- SMMT 2025 production (Automotive Logistics): https://www.automotivelogistics.media/vehicle-logistics/uk-vehicle-production-in-2025-lowest-since-1950s-amid-jlr-cyberattack-and-new-tariffs-smmt-chief-optimistic-for-recovery-in-2026/2596257
- IMI EV technicians: https://fleetworld.co.uk/only-quarter-of-uk-technicians-qualified-to-work-on-electric-vehicles/ ; https://transportandenergy.com/2026/06/11/imi-data-shows-ev-training-stalling/
- Water UK, PR24 £104bn: https://water.org.uk/investing-future/ps104bn-investment-plan/pr24-explained ; Slaughter and May on FDs: https://www.slaughterandmay.com/insights/new-insights/ofwat-publishes-pr24-final-determinations/
- EU Skills water workforce 43,700 (via Marshalls): https://www.marshalls.co.uk/water-management/blog/why-the-construction-skills-gap-threatens-amp8 ; CIWEM Your Future 2025: https://www.ciwem.org/assets/pdf/assets/uploads/Your_Future_Report_2025_Final_compressed.pdf
- Sizewell C FID: https://www.gov.uk/government/news/sizewell-c-gets-green-light-with-final-investment-decision
- Defence 2.5% GDP: https://www.gov.uk/government/news/prime-minister-sets-out-biggest-sustained-increase-in-defence-spending-since-the-cold-war-protecting-british-people-in-new-era-for-national-security
- MAC TSL Stage 1: https://www.gov.uk/government/publications/temporary-shortage-list-stage-1-report/letter-to-the-home-secretary-on-the-temporary-shortage-list-stage-1-report-accessible ; DAC Beachcroft: https://www.dacbeachcroft.com/en/what-we-think/the-migration-advisory-committees-publishes-its-review-of-the-temporary-shortage-list ; Paragon Law (28 occupations): https://www.paragonlaw.co.uk/resources/temporary-shortage-list-update-28-occupations-recommended-by-mac
- MAC Review of the SOL 2023: https://www.gov.uk/government/publications/review-of-the-shortage-occupation-list-2023
