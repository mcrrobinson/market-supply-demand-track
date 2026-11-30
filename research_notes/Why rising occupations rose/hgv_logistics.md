# HGV drivers and logistics / warehouse occupations: why they rose

*Note written 2026-11-02. Repo data: ONS ASHE Table 14 (2011–2025), deflated by the April CPIH index (L522) into April-2025 £. The year-by-year series below comes from a scratch script that reuses `analysis/real_pay.py::_read_table`. No pipeline outputs were changed. External claims are labelled by source type. Logistics UK, the RHA and recruiters (Driver Require etc.) are **interested parties**: what they say is labelled [advocacy].*

## Summary

- **The long-window "win" was earned in 2011–2019, not in 2021.** The HGV median rose from 0.866× the all-employee median (2011–13 average) to 0.898× (2017–19). The 2022 spike reached 0.950×, then fell back to 0.894× in 2025. In 2025 the relative pay is back at the pre-COVID level. From 2019 to 2025 HGV real median pay grew +5.4%, against +5.8% for all employees. The long-window figure of +0.32 pp/yr is therefore drift through the 2010s. The 2021–22 shortage premium has since faded, which is why the SOC 2020 window shows −0.55 pp/yr.
- **The 2021–22 spike was real and broad, but brief.** Real median pay rose +6.6% from 2019 to 2022, against +0.8% for all employees. It rose at every point of the distribution: relative p25 went from 1.08 to 1.12 and relative p75 from 0.69 to 0.74. DfT's employer survey agrees. In Q4 2021, 46% of haulage businesses had raised driver pay in the previous three months (median +£2/hr) and 43% had vacancies. By end-2022 the share raising pay was 16%, and the median rise has been about £1/hr since 2023.
- **Drivers are not earning more by working longer.** Full-time mean paid hours stayed flat at about 49.6/week, roughly 11 hours above the all-employee mean. Full-time paid overtime fell from 5.6 to 4.1 hrs/week. The +1.16 %/yr total-hours signal comes from **headcount**: ASHE employee jobs rose from 167k to 234k. The longest-hours occupation simply got bigger.
- **The cause was a supply squeeze on an old, thin pipeline, met by a demand shock.** ONS APS shows 321k drivers in the year to June 2017 and 268k in the year to June 2021. EU nationals fell from 43k to 28k, and 29% of drivers were 56+. LGV test passes collapsed from 41.4k in 2019/20 to 16.0k in 2020/21 (DVSA). On the demand side, online retail went from 19% to 38% of sales, and transport and storage premises grew 88% over 2011–21 (ONS). Policy responses (test reform, bootcamps, MoD examiners, cabotage, visas) more than refilled the pipeline in 2021–23, with passes of 56k and then 68k. Pay then faded.
- **The warehouse and forklift gains are mostly the minimum-wage floor rising underneath them, not scarcity.** Storage/warehouse median pay fell from 1.34× the adult minimum wage (2011) to 1.12× (2025), and its relative jump came in 2016–17, when the NLW started. Forklift fell from 1.40× to 1.21×. The same squeeze hit HGV drivers: their premium over the floor fell from 1.63× to 1.31×. That squeeze is the mechanism behind the "drivers can earn nearly the same in a warehouse" retention story.

## Data findings (repo / ASHE)

### HGV drivers (8211, same code in SOC 2010 and SOC 2020): year by year

Hourly pay is excluding overtime (ASHE 14.6a, all employees), real £ April 2025. "Rel" is the ratio to the all-employee value at the same percentile. FT weekly is gross weekly pay including overtime (14.1a, full-time). Hours and overtime are full-time means (14.9a, 14.11a).

| Year | ASHE jobs (k) | Nominal median £ | Real median £ | Real p25 | Real p75 | Rel median | Rel p25 | Rel p75 | Real FT weekly £ | Rel FT weekly | FT paid hrs | FT overtime hrs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2011 | 167 | 9.65 | 14.24 | 12.22 | 16.86 | 0.872 | 1.066 | 0.666 | 734 | 0.998 | 49.5 | 5.6 |
| 2012 | 174 | 9.66 | 13.87 | 11.88 | 16.37 | 0.860 | 1.044 | 0.656 | 718 | 0.988 | 49.6 | 5.7 |
| 2013 | 177 | 9.99 | 14.04 | 11.94 | 16.58 | 0.866 | 1.052 | 0.668 | 717 | 0.986 | 49.8 | 5.4 |
| 2014 | 187 | 10.22 | 14.13 | 12.13 | 16.49 | 0.885 | 1.083 | 0.676 | 725 | 1.012 | 50.0 | 6.0 |
| 2015 | 206 | 10.49 | 14.46 | 12.43 | 17.04 | 0.895 | 1.089 | 0.693 | 751 | 1.034 | 50.2 | 5.6 |
| 2016 | 219 | 10.89 | 14.91 | 12.83 | 17.30 | 0.901 | 1.084 | 0.690 | 771 | 1.045 | 50.3 | 5.9 |
| 2017 | 215 | 11.13 | 14.85 | 12.94 | 17.12 | 0.896 | 1.085 | 0.683 | 751 | 1.023 | 49.8 | 5.4 |
| 2018 | 217 | 11.45 | 14.95 | 13.05 | 17.39 | 0.901 | 1.092 | 0.691 | 768 | 1.036 | 50.3 | 5.4 |
| 2019 | 213 | 11.87 | 15.19 | 13.25 | 17.52 | 0.898 | 1.075 | 0.685 | 763 | 1.018 | 49.6 | 4.8 |
| 2020* | 200 | 11.67 | 14.80 | 12.90 | 17.17 | 0.853 | 1.021 | 0.657 | 721 | 0.971 | 48.2 | 3.4 |
| 2021 | 196 | 12.44 | 15.52 | 13.63 | 17.85 | 0.885 | 1.056 | 0.685 | 798 | 1.050 | 50.1 | 4.8 |
| **2022** | 244 | 14.00 | **16.20** | 14.35 | 18.55 | **0.950** | **1.123** | **0.739** | **822** | **1.106** | 49.6 | 4.2 |
| 2023 | 213 | 14.75 | 15.83 | 14.11 | 18.13 | 0.925 | 1.096 | 0.726 | 802 | 1.088 | 49.6 | 4.6 |
| 2024 | 234 | 15.50 | 16.15 | 14.42 | 18.85 | 0.910 | 1.065 | 0.736 | 828 | 1.091 | 49.6 | 4.5 |
| 2025 | 234 | 16.01 | 16.01 | 14.42 | 18.56 | 0.894 | 1.050 | 0.712 | 800 | 1.044 | 48.7 | 4.1 |

*2020 is distorted by furlough and the job-retention scheme (the repo skips it). The median CV is 0.7–1.3% every year, so this is a precise cell.

Period averages of relative median, p25 and p75: 2011–13 **0.866 / 1.054 / 0.664**; 2017–19 **0.898 / 1.084 / 0.686**; 2022 **0.950 / 1.123 / 0.739**; 2023–25 **0.910 / 1.070 / 0.725**.

Real median growth:

| Span | HGV | All employees |
|---|---|---|
| 2011→19 | +6.7% | +3.6% |
| 2019→22 | +6.6% | +0.8% |
| 2022→25 | −1.2% | +4.9% |
| 2019→25 | +5.4% | +5.8% |
| 2011→25 | +12.4% | +9.6% |

What the data show:
1. **The 2010s drift was real and steady.** Most of the long-window gain came in 2013–2016, when relative pay went from 0.866 to 0.901, while jobs rose 177k→219k. Pay and quantity rose together, which is a textbook demand-led tightening. The ONS/DfT shortage narrative also says the pre-COVID shortfall dates from about 2015–16.
2. **The spike peaked in 2022 and was largely gone by 2025** at the median and p25. The top of the distribution kept more of it: relative p75 was still 0.71–0.74 in 2023–25, against 0.69 pre-COVID. The full-time weekly premium also held on longer (1.07 in 2023–25 against 1.03 in 2017–19) before falling back to 1.04 in 2025.
3. **The distribution is compressed.** The HGV p25 is above the all-employee p25 (about 1.05–1.12), while the p75 is only about 0.7×. Driving pays a high floor and little upside, which fits a largely rate-for-the-job occupation set by collective agreements and agencies.
4. **Hours.** Full-time paid hours were flat at 48.7–50.3, and the 2025 figure of 48.7 is the lowest outside 2020. Overtime fell from 5.6 to about 4.2 hrs/week. The pay rise did *not* come through longer hours, and the "ot_change −1.35" in `real_pay_long.csv` agrees. Total-hours growth is jobs growth (+40% in ASHE employee jobs from 2011 to 2025).
5. **The premium over the minimum wage eroded.** The HGV median fell from 1.63× the adult minimum wage (2011) to 1.45× (2019), held at 1.47× in 2022, and dropped to 1.31× (2025). The NLW has risen faster than driver pay, even after the 2022 spike.

### Comparators (relative median to all employees; ratio of median to adult minimum wage)

| Occupation (code) | 2011–13 | 2017–19 | 2022 | 2023–25 | Median ÷ NMW/NLW 2011 → 2025 | Notes |
|---|---|---|---|---|---|---|
| HGV drivers 8211 | 0.866 | 0.898 | 0.950 | 0.910 | 1.63 → 1.31 | Shortage spike in 2022, now faded |
| Fork-lift drivers 8222 | 0.746 | 0.773 | 0.788 | 0.793 | 1.40 → 1.21 | Steady climb with no 2022 spike. Only about 23k jobs (CV about 3%). Total hours fell from 2021 (−7.3 %/yr). |
| Elementary storage 9260 (SOC10) / Warehouse operatives 9252 (SOC20) | 0.722 | 0.738 | 0.749 | 0.754 | 1.34 → 1.12 | Step from 0.718 to 0.743 in 2016–17, when the NLW started. p25 relative went from 0.868 to 0.895 in the same year. This is floor compression. 9252 has `nlw_flag=True`. |
| Van drivers 8212 (SOC10) | 0.716 | 0.725 | – | – | – | Flat. Replaced in SOC 2020 by 8214 and 8219. |
| Delivery drivers & couriers 8214 (SOC20) | – | – | 0.707 | 0.720 | 1.10 (2022) → 1.05 | Near the floor (`nlw_flag`). Jobs grew strongly (101k→146k): an e-commerce quantity signal, not a price signal. |
| Road transport drivers n.e.c. 8219 (SOC20) | – | – | 0.783 | 0.788 | – | Jobs fell 192k→121k from 2022 to 2023. This looks like a coding shift into 8214, not real exit, so the −15 %/yr total hours should not be read as exit. |
| Bus & coach drivers 8213→8212 | 0.881 | 0.894 | 0.839 | 0.888 | 1.66 → 1.33 | The *opposite* timing. Bus pay fell behind in 2020–22 (lost to haulage?) then rose: 2021–25 +2.21 pp/yr, and by 2025 bus relative pay (0.905) is above HGV (0.894). |
| Managers in logistics 1243 (SOC20) | – | – | 1.41 | 1.31 | – | Jobs 20k→33k, pay falling relative to all employees. Classic quantity-without-price. CV 5–9%. |

**Q4 (fork-lift and warehouse):** forklift is not `nlw_flag`ged on its 2011 start-year median (1.40×), but by 2025 it sits at 1.21×, which is within the repo's 25% margin. Its +0.51 pp/yr long-window gain looks mostly like spillover from a rising floor, plus a small skills premium. It has no shortage spike: 2022 relative pay of 0.788 is barely above 2019's 0.793. Warehouse/storage relative gains coincide with NLW steps and not with the e-commerce boom years (2020–21). E-commerce shows up in **quantities**: storage jobs went 463k→586k from 2011 to 2016, and delivery-driver jobs went 101k→146k from 2021 to 2025. It does not show up in price. Warehouse labour looks elastically supplied at near-floor pay.

## Causes (external evidence)

### Supply
- **Ageing and a thin entry pipeline.** ONS APS (year to June 2021): 29% of HGV drivers were 56+, against 19% of all workers, and just under 20% were 16–35, against 36%. The biggest fall was among drivers aged 46–55 (−34k, −29% since 2017). Census 2021 in the repo: 35.5% aged 55+, and 0.19 under-30s per over-55, one of the lowest ratios of any occupation (`stored_shortage=True`). [ONS, Fall in HGV drivers largest among middle-aged workers, 19 Oct 2021](https://www.ons.gov.uk/employmentandlabourmarket/peopleinwork/employmentandemployeetypes/articles/fallinhgvdriverslargestamongmiddleagedworkers/2021-10-19). [advocacy] Logistics UK (2026) puts the average age at 48.1, with 21% aged 60+ and 4.2% aged 16–24 ([trans.info summary](https://trans.info/en/uk-hgv-drivers-fall-safety-508068)).
- **EU driver exit (Brexit and COVID).** ONS APS: EU-national drivers peaked at 43k (year to March 2020) and fell to 28k (June 2021), −30% since 2017. UK nationals fell more in absolute terms: −42k since 2017 and −26k since 2019. **The shortage was mostly domestic attrition, with EU exit as an accelerant.** ONS warns that the LFS is unreliable at this level and that an APS SOC-coding error understated 2020/21 counts ([ONS ad hoc 13633](https://cy.ons.gov.uk/employmentandlabourmarket/peopleinwork/employmentandemployeetypes/adhocs/13633hgvdriversbynationality)).
- **DVSA test backlog in 2020–21.** DVSA DRT321A gives LGV vocational practical tests passed by financial year: 2011/12 24.4k, 2016/17 44.3k, 2018/19 43.1k, 2019/20 41.4k, **2020/21 16.0k**, 2021/22 56.3k, **2022/23 68.0k**, 2023/24 48.4k, 2024/25 42.4k, 2025/26 43.0k. The pass rate rose slowly from 52% to 61%. A missing cohort of roughly 25k passes in 2020/21 was more than made up in 2021–23 (about 40k above a 42k/yr baseline over two years). Caveat: from late 2021 drivers could go straight to C+E without first passing C. Before that, many Class 1 drivers needed two passes, so post-2021 passes are worth *more* new Class 1 drivers per pass. [DVSA DRT321A (gov.uk)](https://www.gov.uk/government/statistical-data-sets/large-goods-vehicle-driving-test-data-by-test-centre). DVSA said it ran 74% more lorry tests in Jan–Mar 2022 than in Jan–Mar 2020 (26,391 vs 15,194) ([gov.uk, 11 Aug 2022](https://www.gov.uk/government/news/huge-increase-in-lorry-driving-tests-following-government-action)).
- **Licence cost (about £3–7k for training, medical, theory and CPC).** This is a sunk entry cost with no public funding before 2021, so it is plausibly why young entry is thin. Evidence is mainly from industry and the Transport Committee. Government paid for licences through the Adult Education Budget in 2021/22 ([gov.uk, 25 Sep 2021](https://www.gov.uk/government/news/more-support-to-help-people-to-become-hgv-drivers-among-package-of-government-measures-to-ease-risk-of-shortages)).
- **IR35 (private-sector off-payroll rules, 6 April 2021).** Recruiters [advocacy] claimed the change added 20–30% to agency driver costs and pushed limited-company drivers to retire or quit ([Motor Transport](https://motortransport.co.uk/16612.article)). HMRC's own qualitative research (34 agencies, Mar 2021) found most agencies expected little direct effect ([HMRC RR609](https://www.gov.uk/government/publications/effects-of-the-off-payroll-working-reforms-on-employment-agencies)). **Not established.** One data implication: drivers moving from personal service companies (outside ASHE) onto PAYE (inside ASHE) could inflate ASHE jobs in 2021–22 (196k → 244k) and shift its pay mix.
- **Working conditions and retention.** The Transport Committee (HC 162, 1 June 2022) blamed "years of under investment", low pay, long and unsocial hours, and poor roadside facilities, and proposed a supply-chain levy if industry did not fix things within two years ([Parliament publication](https://api.parliament.uk/committees/publications/22476)). DfT's employer survey: the top reasons for vacancies in Q4 2024 were "better pay or benefits elsewhere" (37%), "drivers leaving industry" (36%) and "retirement" (34%). In Q4 2021, 89% of firms raising wages cited *retention* ([DfT HGV driver vacancies Oct 2021–Sep 2023](https://www.gov.uk/government/statistics/heavy-goods-vehicle-driver-vacancies-in-the-united-kingdom-october-2021-to-september-2023/heavy-goods-vehicle-driver-vacancies-in-the-united-kingdom-october-2021-to-september-2023)). The repo's NLW-ratio finding (premium over the floor 1.63× → 1.31×) is consistent with retention losses to warehouse and other jobs with no licence or nights.

### Demand
- **E-commerce and warehousing boom.** ONS, 11 Apr 2022: online sales were about 8% of retail in 2011, 19% in Feb 2020 and 38% in Jan 2021 (28% in Feb 2022). Transport and storage premises were +88% from 2011 to 2021, road freight units +114%, and postal/courier units +147%. 2021 warehouse construction orders of £5.6bn were the highest since 1985. Transport and storage full-time staff work nearly 42 hrs/week, and 32% work overtime, the highest share of any industry ([ONS, The rise of the UK warehouse and the golden logistics triangle](https://www.ons.gov.uk/businessindustryandtrade/business/activitysizeandlocation/articles/theriseoftheukwarehouseandthegoldenlogisticstriangle/2022-04-11)). The repo agrees: the strongest e-commerce signal is quantity (delivery drivers, storage jobs, logistics managers), not price.
- **Reopening after COVID in 2021, plus Christmas 2021 and the September 2021 fuel queues.** Tanker (ADR) drivers were explicitly targeted in the 25 Sep 2021 package.

### Government response, 2021–22 ([gov.uk 25 Sep 2021](https://www.gov.uk/government/news/more-support-to-help-people-to-become-hgv-drivers-among-package-of-government-measures-to-ease-risk-of-shortages); [33 measures, 11 Aug 2022](https://www.gov.uk/government/news/huge-increase-in-lorry-driving-tests-following-government-action))
- 5,000 temporary HGV visas (Oct–24 Dec 2021). Take-up was widely reported as small; the scale is trivial against about 270k drivers.
- Skills Bootcamps: initially £10m for up to 3,000 places, later expanded to 11,000.
- Tests: one combined test for rigid and articulated lorries (C+E without C), the off-road manoeuvres module delegated to non-DVSA assessors (from Nov 2021: 10.6k off-road tests in 2021/22), no separate car+trailer test, MoD examiners, 40 extra vocational examiners, and about 50k extra tests a year.
- Nearly 1 million letters to licence holders asking them to return.
- **Cabotage:** unlimited cabotage within 14 days of a laden international arrival, from 28 Oct 2021 to 30 Apr 2022. It went ahead despite 72% of consultation respondents opposing it ([gov.uk consultation outcome](https://www.gov.uk/government/consultations/temporary-extension-to-road-haulage-cabotage)).
- HGV drivers were not placed on the Shortage Occupation List: they fall below the skilled-worker skill and salary threshold. Repo visa intensity: `visa_rate_25` = 0.0, seasonal 0.06. **Migration was not a meaningful substitute.** The adjustment ran through price, plus domestic training capacity.

## What specifically

- **Class 1 (C+E, articulated) vs Class 2 (C, rigid).** ASHE 8211 does not split them. Job adverts and recruiters [advocacy, low reliability] suggest that in 2021–23 Class 1 agency rates rose most (about £16–24/hr advertised, more at the 2021 peak) against Class 2 (about £13–20/hr). The repo's p75 data offer weak support for a top-end story: relative p75 held at 0.72–0.74 after 2022 while the median faded. The 2021 test reform that allowed direct C+E entry targeted the Class 1 bottleneck specifically.
- **Tanker / ADR, night trunking, multi-drop.** No official split. The September 2021 fuel-forecourt crisis was a tanker-driver capacity problem. Government asked industry to speed up the extra tanker qualifications. Treat claims of an ADR premium as plausible but unmeasured here.
- **Agency vs own-account vs haulage.** ASHE covers PAYE employees only. The 10% self-employed (Census 2021) and drivers working through personal service companies are excluded. DfT's survey covers haulage businesses with HGVs on the road. Its non-wage incentives (joining bonuses) peaked at 14% of firms in Q4 2021 and have stayed below 5% since Q3 2023 (median £250–500) ([DfT 2024](https://www.gov.uk/government/statistics/road-freight-statistics-2024/heavy-goods-vehicle-driver-vacancies-in-the-united-kingdom-2024)).
- **Supermarkets / own-account.** In July 2021 Tesco offered a £1,000 joining bonus to new HGV drivers starting by 30 Sep ([Retail Gazette](https://www.retailgazette.co.uk/blog/2021/07/tesco-offers-1000-bonus-to-new-hgv-drivers-amid-shortage-crisis/)). Amazon's £1,000 bonus in the same period was for *warehouse* staff, not drivers ([Retail Gazette](https://www.retailgazette.co.uk/blog/2021/08/amazon-offering-1000-bonus-to-new-warehouse-recruits/)). ASHE hourly pay excludes one-off bonuses, so these do not appear in the series above (ASHE 14.8a "incentive" pay could be checked).
- **Regions.** Not in the repo (ASHE Table 15, region by occupation, is not downloaded). ONS identifies concentrations of warehousing in the "golden triangle" (East Midlands took 20% of 2021 warehouse spending, then Yorkshire, East of England and West Midlands) and in Crawley/Hounslow (Heathrow). This is a natural next pull.

## Is it resolved?

- **Price:** largely yes. By 2025 relative median pay (0.894) is back at its 2016–19 level, and 2022→25 real pay fell 1.2% while all employees gained 4.9%.
- **Pipeline:** yes for 2021–23, then back to normal. Passes were 56k and 68k in 2021–23, then 42–48k in 2023–26, roughly the 2016–20 run-rate. The C+E-direct change means each pass now buys more Class 1 capacity.
- **Vacancies:** the DfT share of haulage firms with driver vacancies went 43% (Q4 2021) → about 20–23% (2023) → 24% (Q4 2024) → 26% (Q4 2025) → 25% (Q1 2026). Missed deliveries due to shortage were 30% at the peak and ≤20% since Q4 2022 ([DfT road freight statistics 2025](https://www.gov.uk/government/statistics/road-freight-statistics-2025)). The acute shortage is gone. A chronic background level of vacancies of about one in four firms remains, and has been edging up since 2024.
- **Quantity:** ASHE employee jobs are 234k in 2024–25 against 213k in 2019, about +10%. LFS/APS headcounts are noisy. [advocacy] Logistics UK cites 283k in Q4 2025, −30k on the year, while other trade summaries cite +36k from Q4 2023 to Q4 2024. Do not lean on LFS quarters.
- **Demographics:** not resolved. 36% are aged 55+ and the young-to-old ratio is 0.19. A retirement wave of about 85k drivers over roughly 10 years is baked in, so this occupation is likely to re-tighten.

**Implication for the "revealed scarcity" reading.** The long-window HGV result is a genuine but modest signal of a decade-long tightening (2013–16), plus a sharp price response to a supply shock in 2021–22 that was resolved by supply. In 2021–22 the binding constraint was administrative (test capacity) and was cleared by policy, so the price signal correctly flagged a transitory constraint. Ranking on 2011→2025 endpoints with averaged end-years captures the 2010s drift and *not* the spike. That is the right behaviour, but it means "beat average pay and hours" here is mainly a 2013–2019 story. The SOC 2020 "oversupply / easy entry" quadrant (2021–25) is mechanically the unwinding of a 2021–22 endpoint that sat near the peak. It is not evidence of a glut. Treat 8211 as **"tight, stored shortage (ageing), recently relieved"**, not as a current shortage.

## Caveats

1. ASHE measures **PAYE employee jobs in April**. It excludes the self-employed (10% of HGV drivers; 32% of delivery drivers) and personal-service-company drivers. April 2021 came before the autumn 2021 peak, so the shock shows up in April 2022.
2. The **hourly pay excluding overtime** metric strips out the overtime premium. For drivers working 49–50 paid hours, the full-time weekly series is the more lived-experience measure. It shows a slightly more persistent premium (about 1.07 in 2023–25 against 1.03 pre-COVID).
3. **SOC 2010 → SOC 2020.** 8211 has the same code and name, and passed the repo continuity test, but the van-driver split (SOC10 8212 → SOC20 8214/8219) and 8219's 2023 drop are coding artefacts. Bus and coach changed code (8213 → 8212).
4. **ASHE jobs counts are sample-weighted and noisy** at the annual level (244k in 2022 vs 213k in 2023). Use multi-year averages.
5. The **DVSA pass counts** exclude delegated examiners' on-road tests, and are not like-for-like across the Nov 2021 module split and the C+E-direct change.
6. The **DfT vacancy survey** started only in Q4 2021, so it has no pre-shortage baseline. It also lets the respondent be a driver, owner or administrator.
7. The **comparator benchmark** is all-employee pay, which is itself pushed up by the NLW at the bottom. That drags down the HGV relative p25 mechanically.
8. Industry shortage numbers ("100,000 short", RHA; "45,000", Transport Committee citing industry) are **not measured vacancies**. They come from interested parties' models.
9. The IR35, Class 1/2, ADR, regional and agency-rate claims are not testable with the repo's ASHE Table 14. They would need ASHE Table 15 (regions), ASHE microdata (SRS: industry × occupation, public vs own-account), or IDR pay-settlement data.

## Sources

Official and parliamentary:
- ONS (2021), *Fall in HGV drivers largest among middle-aged workers*: https://www.ons.gov.uk/employmentandlabourmarket/peopleinwork/employmentandemployeetypes/articles/fallinhgvdriverslargestamongmiddleagedworkers/2021-10-19
- ONS ad hoc 13633, *HGV drivers by nationality*: https://cy.ons.gov.uk/employmentandlabourmarket/peopleinwork/employmentandemployeetypes/adhocs/13633hgvdriversbynationality
- ONS FOI-2023-1396, *HGV driver numbers* (APS on Nomis, SOC 8211): https://cy.ons.gov.uk/aboutus/transparencyandgovernance/freedomofinformationfoi/hgvdrivernumbersintheuksince2000
- ONS (2022), *The rise of the UK warehouse and the golden logistics triangle*: https://www.ons.gov.uk/businessindustryandtrade/business/activitysizeandlocation/articles/theriseoftheukwarehouseandthegoldenlogisticstriangle/2022-04-11
- DfT, *HGV driver vacancies in the UK, Oct 2021–Sep 2023*: https://www.gov.uk/government/statistics/heavy-goods-vehicle-driver-vacancies-in-the-united-kingdom-october-2021-to-september-2023/heavy-goods-vehicle-driver-vacancies-in-the-united-kingdom-october-2021-to-september-2023
- DfT, *HGV driver vacancies in the UK, 2024*: https://www.gov.uk/government/statistics/road-freight-statistics-2024/heavy-goods-vehicle-driver-vacancies-in-the-united-kingdom-2024
- DfT, *Road freight statistics 2025*: https://www.gov.uk/government/statistics/road-freight-statistics-2025
- DVSA, LGV driving test data (DRT321A national annual series, downloaded 2026-11-02): https://www.gov.uk/government/statistical-data-sets/large-goods-vehicle-driving-test-data-by-test-centre
- DfT, *Driver and rider testing statistics Apr 2022–Mar 2023*: https://www.gov.uk/government/statistics/driver-and-rider-testing-and-instructor-statistics-april-2022-to-march-2023/driver-and-rider-testing-and-instructor-statistics-april-2022-to-march-2023
- gov.uk (25 Sep 2021), *Package of measures*: https://www.gov.uk/government/news/more-support-to-help-people-to-become-hgv-drivers-among-package-of-government-measures-to-ease-risk-of-shortages
- gov.uk (11 Aug 2022), *Huge increase in lorry driving tests*: https://www.gov.uk/government/news/huge-increase-in-lorry-driving-tests-following-government-action
- gov.uk, *Temporary extension to road haulage cabotage* (consultation outcome): https://www.gov.uk/government/consultations/temporary-extension-to-road-haulage-cabotage
- HMRC RR609 (2021), *Effects of the off-payroll working reforms on employment agencies*: https://www.gov.uk/government/publications/effects-of-the-off-payroll-working-reforms-on-employment-agencies
- House of Commons Transport Committee, *Road freight supply chain*, HC 162 (1 June 2022): https://api.parliament.uk/committees/publications/22476
- MAC, *Review of the Shortage Occupation List 2023*: https://www.gov.uk/government/publications/review-of-the-shortage-occupation-list-2023

Industry / press (interested parties or secondary; use with caution):
- Logistics UK, *HGV driver pay surged 12%* (LFS analysis, Feb 2022) [advocacy]: https://logistics.org.uk/logistics-magazine-portal/logistics-magazine-features-listing/auto-restrict-folder/24-02-22/hgv-driver-pay-has-surged-by-12-logistics-uk-s-ski
- trans.info summary of the Logistics UK 2026 reports [advocacy]: https://trans.info/en/uk-hgv-drivers-fall-safety-508068
- Motor Transport on IR35 agency costs (Driver Require estimates) [advocacy]: https://motortransport.co.uk/16612.article
- Retail Gazette on the Tesco HGV bonus (Jul 2021): https://www.retailgazette.co.uk/blog/2021/07/tesco-offers-1000-bonus-to-new-hgv-drivers-amid-shortage-crisis/
- Retail Gazette on the Amazon warehouse bonus (Aug 2021): https://www.retailgazette.co.uk/blog/2021/08/amazon-offering-1000-bonus-to-new-warehouse-recruits/

Repo: `output/real_pay_long.csv`, `output/real_pay_soc2010.csv`, `output/real_pay_soc2020.csv`, `output/census_overlay.csv`; ASHE Table 14 tables 14.1a, 14.5a, 14.6a/b, 14.9a, 14.11a (2011–2025); CPIH L522.
