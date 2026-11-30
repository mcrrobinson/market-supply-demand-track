# Vets, vet nurses and animal care: why pay rose (or didn't)

Niche-scan follow-up. Occupations: veterinarians (SOC 2010 2216 / SOC 2020 2240), veterinary nurses (6131 → 3240), animal care services n.e.c. (6139 → 6129) as a contrast. Written 2026-11-02.

## Summary (verdicts)

| Occupation | Repo headline | Verdict |
|---|---|---|
| **Veterinarians 2011–19** (−1.30 pp/yr) | Lagging, "oversupply / easy entry" | **Real, and supply-driven.** Plenty of EU graduates (about half of new RCVS registrants each year) plus rising UK graduate output held pay down while ASHE employee headcount doubled (10k → 23k). Consolidation also changed who counts as an employee. Prices rose with all-employee wages while vet pay stood still, so the margin went to practice owners and acquirers. |
| **Veterinarians 2021–25** (+1.19 pp/yr) | Rising | **Real scarcity, partly passed through. Not floor-driven.** Supply shock: EU registrants fell 75% from 2018/19 to 2021/22, removals from the register rose, and part-time working spread. Demand shock: the pandemic pet boom and "humanised" spending. Big corporate groups competed for staff. But customer prices rose faster than vet pay, and the CMA found salaries explain at most half of price rises, with four of six large groups earning well above their cost of capital. The headcount fall in ASHE (−15 pp/yr hours) is a sampling artefact: the RCVS register grew. |
| **Vet nurses 2011–19** (+0.60) | Modest rise | **Mostly composition and noise.** The NLW multiple fell from 1.49 to 1.34, so nurses lost ground on the floor. They gained only against the all-employee median (0.80 → 0.83), and that is within CV noise (CV 3–5%, about 11–12k jobs). |
| **Vet nurses 2021–25** (+1.12) | Rising | **Mostly floor-driven, with a small scarcity premium in 2024–25.** The NLW multiple is flat (1.32 → 1.31) and p10 sits on the NLW. There is **no artefact at the SOC change**: relative pay was 0.832 in 2019 and 0.834 in 2021, so moving from a care code to an associate-professional code did not lift pay. The 2021 headcount of 30k is a one-year sampling outlier. Relative pay steps up only in 2024–25 (0.82 → 0.89, p75 +11% in 2025), consistent with the CMA's finding of 5–12%/yr remuneration growth at the large groups. The register grew 37% (2019–24), so supply is expanding. |
| **Animal care n.e.c.** (NLW-flagged) | Policy-bound | **Floor-driven.** The NLW multiple fell from 1.26 to 1.04, and by 2025 the median is barely above the floor. Yet the customer price of kennel boarding rose 56% in 2021–25 against +30% wages, so demand was strong but it did not reach wages (an easy-entry, 54% self-employed workforce). |

## Data (repo / ONS ASHE Table 14, raw year-by-year)

Median gross hourly pay excluding overtime (14.6a), with jobs, CV of the median (14.6b), mean total paid hours (14.9a), multiple of the adult minimum wage, and ratio to the all-employee median. 2011–20 use SOC 2010 codes; 2021+ use SOC 2020. Script: `/tmp/claude-1000/-home-matt-market-supply-demand-track/982c5a36-b1b8-4752-86ad-a9ac457d62d8/scratchpad/niche/vets/series.py` (output series.csv).

### Veterinarians (2216 → 2240)
| yr | jobs k | median | p25 | p75 | CV | hrs | ×NLW | ×all-emp |
|---|---|---|---|---|---|---|---|---|
| 2011 | 10 | 18.37 | 13.16 | 21.78 | 7.3 | 38.3 | 3.10 | 1.66 |
| 2012 | 11 | 18.18 | 13.65 | 23.66 | 10.0 | 36.8 | 2.99 | 1.62 |
| 2013 | 13 | 19.80 | 15.02 | 22.68 | 7.2 | 35.8 | 3.20 | 1.72 |
| 2014 | 13 | 20.94 | 15.86 | 24.19 | 7.2 | 35.0 | 3.32 | 1.81 |
| 2015 | 15 | 19.98 | 15.74 | 24.99 | 6.9 | 34.4 | 3.07 | 1.71 |
| 2016 | 16 | 19.76 | 15.62 | 23.15 | 6.5 | 33.2 | 2.74 | 1.63 |
| 2017 | 17 | 18.95 | 15.37 | 22.91 | 6.9 | 35.5 | 2.53 | 1.53 |
| 2018 | 18 | 19.16 | 14.96 | 23.44 | 6.8 | 35.3 | 2.45 | 1.51 |
| 2019 | 23 | 19.64 | 15.24 | 23.86 | 5.8 | 36.1 | 2.39 | 1.49 |
| 2020 | 16 | 19.02 | 15.32 | – | 7.9 | 33.2 | 2.18 | 1.39 |
| 2021 | 27 | 20.81 | 17.04 | 25.31 | 4.6 | 34.3 | 2.34 | 1.48 |
| 2022 | 23 | 22.48 | 18.00 | 27.13 | 6.3 | 35.0 | 2.37 | 1.53 |
| 2023 | 20 | 24.97 | 19.66 | 28.87 | 6.4 | 36.5 | 2.40 | 1.57 |
| 2024 | 16 | 26.44 | 20.54 | 30.47 | 7.5 | 34.9 | 2.31 | 1.55 |
| 2025 | 16 | 27.93 | 21.01 | 32.90 | 7.4 | 33.8 | 2.29 | 1.56 |

- Over 2011–19 nominal pay was flat at about £18–21 while the all-employee median rose 19%. Relative pay slid every year from 2014 (1.81) to 2019 (1.49), and over the same years jobs doubled. That is a steady trend, not a jump.
- Over 2021–25 the gain against the all-employee median comes almost entirely in 2021–23 (1.48 → 1.57), then flattens. p25 rose 23% and p75 30%, so the whole distribution moved, not just a mix shift.
- **The NLW test does not bind** for vets: the multiple is 2.3×, well beyond the roughly £2 spillover band. It is falling slightly (2.34 → 2.29) because the NLW rose 37%, faster than vets' +34%. Vets beat the all-employee median (+27%) but not the floor.
- There is no SOC-change jump: 2019 relative pay was 1.49 and 2021 was 1.48.
- **Headcount 27k → 16k is noise or coverage, not exit.** The RCVS register says UK-practising vets rose from 26,805 (Mar 2020) to 27,230 (2021), 27,743 (2022), 28,823 (2023) and 30,138 (2024). ASHE covers employees only, CVs are 6–7.5%, and some vets moved into self-employed locum work (Census 2021: 14.9% of vets self-employed). The repo's "supply leaving" quadrant and −15.3 hours figure for 2240 should **not** be read as vets leaving.
- Visa reliance (repo): 24.1 Skilled Worker grants per 1,000 jobs (2021–23, SOC 2010) and 21.3 (2025, SOC 2020). This is high; migration is a material channel.

### Veterinary nurses (6131 → 3240)
| yr | jobs k | median | p10 | p25 | p75 | CV | ×NLW | ×all-emp |
|---|---|---|---|---|---|---|---|---|
| 2011 | 11 | 8.84 | 6.06 | 7.37 | 10.19 | 5.0 | 1.49 | 0.80 |
| 2013 | 11 | 9.40 | 6.55 | 7.65 | 10.71 | 4.7 | 1.52 | 0.82 |
| 2015 | 12 | 9.92 | 6.81 | 8.07 | 11.07 | 4.1 | 1.53 | 0.85 |
| 2016 | 11 | 10.05 | 7.42 | 8.49 | 11.31 | 4.7 | 1.40 | 0.83 |
| 2017 | 12 | 10.25 | 7.26 | 8.82 | 11.78 | 4.0 | 1.37 | 0.83 |
| 2018 | 12 | 10.42 | 7.80 | 8.45 | 11.96 | 5.2 | 1.33 | 0.82 |
| 2019 | 12 | 11.00 | 7.97 | 8.83 | 12.54 | 4.2 | 1.34 | 0.83 |
| 2020 | 10 | 10.59 | – | 8.71 | 13.03 | 8.3 | 1.21 | 0.77 |
| 2021 | **30** | 11.72 | 8.91 | 9.99 | 13.20 | 3.7 | 1.32 | 0.83 |
| 2022 | 15 | 12.73 | – | 10.67 | 13.92 | 5.4 | 1.34 | 0.86 |
| 2023 | 17 | 13.14 | 10.59 | 11.71 | 14.75 | 4.3 | 1.26 | 0.82 |
| 2024 | 22 | 14.71 | 11.62 | 12.79 | 16.34 | 3.5 | 1.29 | 0.86 |
| 2025 | 20 | 15.94 | 12.40 | 14.61 | 18.20 | 3.0 | 1.31 | 0.89 |

- The 2016 NLW introduction cut the multiple from 1.53 to 1.40. After that the median has tracked about 1.3× the floor every year. p10 sat at about 1.0× NLW in 2021–25 (8.91 vs 8.91, 12.40 vs 12.21).
- 2025 is the first year the median clearly outpaced the floor (+8.4% vs NLW +6.7%), with p25 +14% and p75 +11%. One year at CV 3% is suggestive, not proof.
- Composition: ASHE jobs about 12k (2019) → about 20k (2025). Ignore 2021's 30k: one-year spikes in ASHE job counts are sampling noise. The RCVS VN register rose from 17,168 (2019) to 23,540 (2024), so headcount and pay both rose, which looks like demand-led growth with expanding supply.
- Census 2021: 2.5% self-employed, 2.8% aged 55+. Visa grants are negligible (0.1–1.1 per 1,000).

### Animal care services n.e.c. (6139 → 6129)
Median rose from 7.49 (2011) to 9.00 (2019), then from 9.78 (2021) to 12.71 (2025). The NLW multiple fell 1.26 → 1.10 → 1.04, and p10 sits on or below the floor (young workers, apprentices). Relative to the all-employee median: 0.68 → 0.68 → 0.71. Jobs: 23k → 27k → 36k. The CV is low (1–5%). Census: 54% self-employed, so ASHE sees less than half the workforce.

## Customer-side revealed price signal

**ONS CPI 09.3.5.0 "Veterinary and other services for pets" (L7HH, 2015=100), April values:** 2015 99.8 · 2016 101.9 · 2017 105.0 · 2018 107.4 · 2019 111.8 · 2020 116.3 · 2021 120.6 · 2022 128.5 · 2023 144.0 · 2024 158.8 · 2025 170.4 · 2026 180.1 (Sep 2026 183.8). The series starts in 2015, so it cannot cover 2011–14. Script: `/tmp/claude-1000/-home-matt-market-supply-demand-track/982c5a36-b1b8-4752-86ad-a9ac457d62d8/scratchpad/niche/vets/price.py`.

| window | vet CPI | vet median pay | VN median pay | all-employee median | CPIH |
|---|---|---|---|---|---|
| 2015→19 | +12.0% | **−1.7%** | +10.9% | +12.8% | +7.7% |
| 2021→25 | **+41.3%** | +34.2% | +36.0% | +27.3% | +24.7% |
| 2015→25 | +70.7% | +39.8% | +60.7% | +52.7% | +37.8% |
| 2016→23 (CMA window) | +41.3% | +26.4% | +30.7% | +31.9% | +27.5% |

- In 2015–19 vet prices rose about in line with all wages (price/all-wage ratio flat at 8.4–8.5) while vet pay fell, so the price-to-vet-wage ratio rose from 4.99 to 5.69. Customers paid more; vets did not get it. That is consistent with abundant EU supply and margin capture during the consolidation wave.
- In 2021–25 prices rose 13% in real terms (CPIH-deflated), the price-to-all-wage ratio went from 8.58 to 9.52, and price-to-vet-wage from 5.80 to 6.10. Prices outran vet pay in both windows.
- The CPI basket understates the CMA's practice-level measure: CMA found average prices +63% from Jan 2016 to Dec 2023, against CPI L7HH +41% (Apr 2016 → Apr 2023).
- Animal care contrast (CPI local price quotes, item 430622 "dog kennel fees daily charge", median quote): £11 (2011) → £15 (2019) → £16 (2021) → £17 (2022) → £22.50 (2024) → £25 (2025). That is +36% in 2011–19 against +20% for the animal care median wage, and **+56% in 2021–25 against +30%**. Customer demand was strong, but with floor-pinned, easy-entry labour the price rise went to margins and other costs, not wages. (Vet fees are not in the local price-quote files; they are collected centrally.)

## Causes

### Vets: why they lagged in 2011–19
1. **EU supply flood (administrative, RCVS).** New registrations by place of qualification: EU/EEA rose from 975 (2015/16) and 976 (2016/17) to 1,005 (2017/18) and 1,324 (2018/19). That was 47–55% of all new registrants each year, against UK graduates of 868–910. Spain, Romania, Italy, Portugal and Poland supplied 100–290 each. The 2018/19 spike was a pre-Brexit rush (RCVS Facts 2021, 2024).
2. **Migration policy.** Vets were removed from the Shortage Occupation List in 2011 and restored in 2019 (MAC/Home Office). In the 2010s free movement made SOL status irrelevant.
3. **Consolidation and composition.** Large groups owned about 10% of practices in 2013 and about 60% by 2024–26 (CMA). Buyouts turn partner-owners and new hires into PAYE employees, so ASHE's vet employee count doubled (10k → 23k) with a young, EU-heavy intake. ASHE sees employees, not owner profits, so practice-owner returns are not in this pay series.
4. **Prices rose anyway** (vet CPI +12% 2015–19 vs vet pay −2%). The rent went to owners. The CMA's acquisition analysis finds post-acquisition price rises at "at least three of five" groups studied.

### Vets: why they rose in 2021–25
1. **Brexit supply cut (administrative, RCVS Table 4).** EU/EEA/EAEVE new registrants: 1,314 (2018/19) → 988 → 671 → **325 (2021/22)** → 583 → 711 (2023/24; the recovery includes 166 Turkey-qualified graduates via EAEVE recognition). The EU share of new registrants fell from 54% to 22%, recovering to 34%. Total new registrations fell from 2,418 to 1,480, then rose to 2,113. RCVS's temporary recognition of EAEVE-accredited EU schools (from June 2019, repeatedly extended, ending January 2029) softened the cut.
2. **Leavers up.** Register removals rose 933 (2019) → 1,084 → 1,209 → 1,267 → 1,085 → **1,564 (2024)**. Part-time working among vets rose from 11% (2000) to 27% (2024) (RCVS/IES survey, cited by CMA ¶2.29; a stated source). That means more heads per FTE.
3. **Demand shock.** UK Pet Food puts the population at about 12m dogs in 2021, 13.5m dogs and 12.5m cats in 2024, and 17.2m households (60%) owning pets. This is a **stated/survey** source, and its method broke in 2021, so the pre/post comparison is unreliable. PDSA/YouGov shows dogs rising steadily from 8.2m (2011) to 10.6m (2024). Revealed spending: ABI pet insurance payouts went from £785m (2018) to £1.23bn (2024), a record, with 1.8m claims. The CMA's summary ¶9–10 names Brexit, the pandemic pet boom, part-time working and "humanisation" (demand for advanced treatment) together.
4. **Corporate bidding for staff.** CMA ¶7.114: remuneration per FTE at four large groups rose "typically 5–12%" a year over 2021–24 for vets, nurses and support staff, above ONS rates (ONS vet nurse earnings +5.6%). Independents report losing staff to corporate packages, relying on locums, and labour costs rising from 48% to 51% of turnover (2021–25, 130 independents' accounts).
5. **But prices outran pay (CMA final report, 24 Mar 2026).** Average prices rose 63% (Jan 2016–Dec 2023) against 32% CPI. Salary increases "can, at most, explain around half" of large-group price increases (¶7.14). With a labour cost share of about 50%, wage pass-through should be about half of wage growth, and the large groups' treatment price growth exceeded wage plus services-CPI cost growth (Table 7.5). **The large groups' ROCE averaged 19% against a cost of capital of about 9%**, with £899m of economic profit over 2020–24. CVS, IVC, Pets at Home and VetPartners were materially above the cost of capital; Linnaeus (Mars) and Medivet were not. Prices at five of six large groups ran about 18% above independents. Remedies: price lists and ownership branding, a prescription fee cap, no divestitures.
6. **Pipeline response.** UK graduate registrants rose 868 (2017/18) → 1,152 (2023/24). New schools: Surrey (first graduates 2019), Harper & Keele (intake 2020; first 90 graduates in July 2025, 91 admitted to the register in 2025 per RCVS Registration Committee papers), Aberystwyth/RVC (2021), UCLan (about 120 places) and SRUC (about 65 places, first graduates about 2029). The RCVS 2024 Workforce Modelling Report projects 44,760 UK-practising vets by 2035, with supply rising from 91% of demand (2023) to about 99% (2035); BVA calls this optimistic. Implication: the 2021–23 premium should erode, and in the repo data it already flattens in 2023–25 (relative pay 1.57 → 1.56).
7. Visa route: vets were taken off the SOL/ISL in April 2024, and the general Skilled Worker threshold rise affects young overseas vets (BVA submission; stated). Overseas registrations fell in Q4 2024–Q2 2025 year on year (RCVS Registration Committee papers, Apr/Oct 2025).

### Vet nurses
- Pay is anchored to the NLW (about 1.3×). Both the 2021–25 nominal gain (+36%) and most of the relative gain are the floor rising 37%, plus spillover. The SOC 2020 reclassification into associate professionals did **not** move pay. Schedule 3 / VSA reform (protecting the "veterinary nurse" title and widening delegated tasks) is still only proposed: Defra consultation ran Jan–Mar 2026, with no legislation yet. It **cannot** explain past pay.
- The small 2024–25 premium matches corporate competition for nurses (CMA ¶7.114–7.116: large-group nurse remuneration growth above ONS's 5.6%) and the 2023–24 NLW jumps (+9.7%, +9.8%) compressing differentials, which employers then partly restored in 2025.
- Supply is not tight on the register: VN new registrations ran 1,913 (2022), 1,790 (2023), 1,653 (2024), against removals of 618–726. The register grew 37% in five years. Falling new registrations (2022 → 2024) is worth watching.

### Animal care n.e.c. (kennel, cattery, grooming, animal care assistants)
Floor-driven, with a 54% self-employed, easy-entry workforce. Customer prices for boarding jumped (+56% in 2021–25) but wages tracked the NLW. That is demand without labour scarcity.

## What specifically
- **Vets:** small-animal first-opinion and out-of-hours practice at the large groups is where the bidding happened (CMA). RCVS projects the biggest demand growth among small-animal vets (+62% to 2035). Government (APHA/OV) vet vacancies are above 25% (RCVS workforce report via BVA). Locums: independents are more exposed, and locum pay is excluded from large-group data. The sharpest supply hit was Spanish, Italian and Romanian graduates (Spain 292 → 46, Italy 150 → 22, Romania 209 → 25 between 2018/19 and 2021/22).
- **Vet nurses:** registered VNs at corporate groups. Unregistered "nurses" and auxiliaries may be coded in 3240 too (the title is unprotected), which dilutes the median.

## Caveats
- ASHE vet and VN cells are small (10–30k jobs). Vet CVs are 6–10%, so single-year moves of ±5% are noise. Use 2-year endpoints, as the repo does.
- ASHE excludes partners, owners and self-employed locums. For vets the money is partly in profits (the CMA's ROCE), which this pay series cannot see.
- CPI L7HH is a fixed basket of a few services; the CMA's 63% comes from practice transaction data. Both point the same way.
- Pet-population figures are surveys with method breaks (stated). Insurance payouts and RCVS register counts are administrative (revealed).
- The CMA's large-group remuneration figures are redacted per group; only ranges are public.

## Sources
- ONS CPI L7HH Veterinary and other services for pets: https://www.ons.gov.uk/economy/inflationandpriceindices/timeseries/l7hh/mm23 ; D7EU pets and related products/services: https://www.ons.gov.uk/economy/inflationandpriceindices/timeseries/d7eu/mm23
- ONS CPI local price quotes (repo `data/raw/cpi_quotes`, item 430622 kennel fees); ONS ASHE Table 14 (repo `data/raw/ashe14_*`); repo `output/real_pay_*.csv`, `output/census_overlay.csv`.
- CMA, Veterinary services for household pets, final decision report (24 Mar 2026): https://www.gov.uk/government/publications/veterinary-services-for-household-pets-final-decision-report ; Part A: https://assets.publishing.service.gov.uk/media/69c2ad1b3ed0546101e0dbe8/Final_decision_report_-_Part_A__24.3.26_.pdf (¶2.28–2.33, 7.14, 7.60, 7.107–7.134, Tables 7.1, 7.4, 7.5); Summary: https://assets.publishing.service.gov.uk/media/69c2aed8a661abbaa1cf9dde/Summary_of_final_report_24.3.26.pdf (¶9–11, 34–38); case page: https://www.gov.uk/cma-cases/veterinary-services-market-for-pets-review
- RCVS Facts 2021–2024 (register totals, new registrations by country, removals, VN register): https://www.rcvs.org.uk/sites/default/files/2026-02/rcvs-facts-2024.pdf , https://www.rcvs.org.uk/sites/default/files/2026-02/rcvs-facts-2023.pdf , https://www.rcvs.org.uk/sites/default/files/2026-02/rcvs-facts-2022.pdf , https://www.rcvs.org.uk/sites/default/files/2026-02/rcvs-facts-2021.pdf
- RCVS Registration Committee papers Apr/Oct 2025 (overseas registrations down; Harper & Keele 91 registrants): https://www.rcvs.org.uk/sites/default/files/2026-01/rc-unclassified-oct-2025-papers.pdf
- RCVS EAEVE temporary recognition: https://www.rcvs.org.uk/about-us/news-and-views/news/rcvs-council-votes-to-extend-registration-arrangements-with-european-vet-schools-for-further-year ; https://www.rcvs.org.uk/veterinary-professionals/registration/join-the-register-of-veterinary-surgeons/europe ; Vet Times on EU registrations: https://www.vettimes.com/news/vets/small-animal-vets/temporary-policy-on-eu-vet-graduates-extends-for-12-months
- SOL: vets added 2019 (removed 2011): https://www.farmersjournal.ie/veterinary-added-to-uk-list-of-professions-in-shortage-467656 ; removed April 2024: https://www.stoneking.co.uk/news/general/stone-king-partner-featured-vet-times-piece-impact-immigration-reforms-profession ; BVA submission (stated): https://www.bva.co.uk/media/6758/bva-submission-to-mac-salary-requirements-for-sw-visa.pdf
- Pet population (stated/survey): https://www.ukpetfood.org/industry-hub/data-statistics-/uk-pet-population-.html ; PDSA PAW 2024: https://www.pdsa.org.uk/what-we-do/pdsa-animal-wellbeing-report/paw-report-2024/pet-populations
- ABI pet insurance payouts: https://www.abi.org.uk/media-hub/news-post/insurance-payouts-for-pawly-pets-top-1-billion-for-third-year-in-a-row ; 2018: https://www.yorkshirepost.co.uk/business/pet-insurers-paid-out-record-ps785m-in-2018-1756474
- New vet schools: https://www.vettimes.com/news/vets/wellbeing-at-work/first-harper-and-keele-cohort-celebrates-graduation ; https://www.keele.ac.uk/about/news/2020/october/vet-school/first-student-cohort.php ; https://vethelpdirect.com/vetblog/2023/05/29/why-are-there-so-many-new-vet-schools-now/
- VSA reform consultation (2026): https://www.rcvs.org.uk/about-us/news-and-views/news/rcvs-publishes-response-to-government-consultation-on-vsa-reform ; https://bsava.com/article/reform-of-the-veterinary-surgeons-act-the-biggest-reform-of-the-veterinary-sector-in-sixty-years/
