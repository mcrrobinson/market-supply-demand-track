# Non-price "revealed behaviour" signals of UK labour scarcity by occupation (time, quantity, flow, demographic)

Scope note: this research ran on a limited tool budget (about 16 searches and fetches, on 2026-11-01). Items marked **[unverified: from prior knowledge]** were not confirmed against a source in this session. The report writer should treat them as leads to check, not as findings. Every other claim has an inline source.

---

## 1. Hours and overtime (ASHE Table 14 paid overtime; total hours)

### Takeaway
ASHE Table 14 gives annual 4-digit SOC estimates of paid hours and earnings back to 1997. A paid-overtime-hours sub-table is very likely included but was not confirmed this session. The Migration Advisory Committee (MAC) dropped overtime as a shortage indicator but added "change in total hours" in 2023. Hours rising alongside real pay is therefore an accepted, literature-backed scarcity signal in the UK.

### Cited Findings
- ASHE Table 14 (SOC 2010 page) holds "Annual estimates of paid hours worked and earnings for UK employees by sex, and full-time and part-time, by four-digit Standard Occupational Classification". Editions run from 1997 to 2026 provisional, with the latest release on 22 Oct 2026. The 2011 provisional edition is coded to SOC 2000 and the 2011 revised edition to SOC 2010. Access is a free xlsx/zip download. — [ONS ASHE Table 14](https://www.ons.gov.uk/employmentandlabourmarket/peopleinwork/earningsandworkinghours/datasets/occupation4digitsoc2010ashetable14)
- A correction of 19 Dec 2025 suppressed ASHE 2025 provisional estimates for SOC 3312 (police officers, sergeant and below), and for 331 and 33, in London, the South East, the East and the UK. — [ONS ASHE Table 14](https://www.ons.gov.uk/employmentandlabourmarket/peopleinwork/earningsandworkinghours/datasets/occupation4digitsoc2010ashetable14)
- A SOC 2020 mapping error in ASHE 2021 results (correction published 27 June 2022) mainly affects Tables 2, 3, 14, 20 and 26. The SOC 2010 to SOC 2020 move is a series break. — [ONS ASHE Table 14, all employees](https://www.ons.gov.uk/employmentandlabourmarket/peopleinwork/earningsandworkinghours/datasets/earningsandhoursworkedallemployeesashetable14)
- The ASHE microdata (UK Data Service, SN 6689, Secure Lab) contains a paid overtime hours variable (`Ovhrs`). — [UKDS ASHE user guide 2022](https://doc.ukdataservice.ac.uk/doc/6689/mrdoc/pdf/6689_userguide_2022.pdf)
- **[unverified: from prior knowledge]** The Table 14 zip contains sub-tables 14.1 to 14.18. 14.4 is weekly overtime pay, 14.9 is total paid hours, 14.10 is basic paid hours and 14.11 is paid overtime hours, each by 4-digit SOC with median, mean and percentiles. The ONS page lists no sub-tables, so open the zip to confirm.
- In 2023 the MAC cut its shortage methodology from nine indicators to four, built from wages, vacancies and employment. The one new indicator is "change in total hours", taken from the APS (Annual Population Survey). Real median hourly pay comes from ASHE deflated by CPIH, which is the same construction as this project. Vacancies per 100 employees come from APS and Lightcast job adverts. — [MAC SOL methodology review 2023](https://assets.publishing.service.gov.uk/media/643687b989f19f00133cfb7f/SOL_methodology_review.pdf)
- In 2007 the MAC chair listed overtime hours as a candidate top-down shortage indicator, alongside vacancies and skill gaps. — [David Metcalf, LSE](https://www.lse.ac.uk/geography-and-environment/research/lse-london/documents/Archive/HEIF-2/David-Metcalf.pdf); see also [MAC Methodology report (2008)](https://assets.publishing.service.gov.uk/media/5a7d6a34ed915d2d2ac08d51/MAC_Methodology_report.pdf)
- The MAC's Temporary Shortage List (TSL) stage 2 report says wage growth, vacancies, hours worked and employer evidence each provide useful information, but none is decisive on its own. — [MAC TSL Stage 2 report](https://assets.publishing.service.gov.uk/media/6a60e04534dfb74772f96d70/MAC_TSL_Stage_2_report.pdf)
- ONS reported that a May 2026 operational issue in LFS collection had a "small, noticeable effect on average hours and total hours worked". This is a caution for 2026 LFS/APS hours by occupation. — [ONS Labour market transformation, Aug 2026](https://www.ons.gov.uk/employmentandlabourmarket/peopleinwork/employmentandemployeetypes/articles/labourmarkettransformationupdateonprogressandplans/august2026)

### Inferences
- **Why it is revealed:** paid overtime is a payroll fact. It comes from HMRC-PAYE-sampled employer returns for a reference pay period, not from employer opinion. If employers cannot hire, they raise hours on the existing workforce first. Paid overtime is costly (often at a premium), so a sustained rise is a costly signal.
- **How to plug in:** pull 14.9 and 14.11 (median and mean) by 4-digit SOC for 2011–2025. Compute (a) the change in mean paid overtime hours per full-time employee relative to all employees, and (b) the overtime share of paid hours. Treat "real pay up AND overtime up" as stronger evidence than pay alone. For the public sector, where pay is set by policy, overtime may still move: NHS bank shifts and police overtime are partly a rationing response.
- **Biases:** much overtime is unpaid, especially in professional and public-sector roles such as teachers and doctors, and ASHE records only paid overtime. Median overtime is zero for many occupations, so use the mean. Sample sizes at 4 digits are small, so check ONS quality flags (CVs, shown as x when suppressed). Self-employed workers are excluded. Total hours from APS/LFS combine headcount and hours, which is how the MAC uses them, and APS/LFS has quality problems (see section 2).
- A cheaper total-hours proxy: ASHE headcount (number of jobs) × mean paid hours from Table 14 gives "total paid hours" by SOC. This would mirror the MAC indicator without relying on the LFS.

### Gaps
- The exact sub-table numbering (14.11 = paid overtime hours) was not confirmed. Open the zip.
- No UK academic paper was found that uses ASHE paid overtime by occupation specifically as a shortage indicator, beyond the MAC's 2008 methodology and Metcalf's speech. The 2008 MAC methodology may have included overtime-related indicators, but its contents were not checked.

---

## 2. Job tenure, job-to-job moves and quit rates (LFS longitudinal, LEED, TLFS)

### Takeaway
UK job-to-job flows by occupation have to be built from the LFS two-quarter or five-quarter longitudinal datasets (UK Data Service). LFS quality is weak, and the official alternatives, LEED payroll flows from late 2026 and TLFS two-quarter datasets in Q3 2027, are not yet available at occupation level. Bank of England work supports job-to-job moves as a tightness indicator.

### Cited Findings
- ONS plans to publish experimental labour market flows from the Linked Employer-Employee Dataset (LEED) in late 2026. These will cover moves into and out of payrolled employment, including job-to-job moves. The TLFS roadmap targets UK two-quarter longitudinal datasets for flow estimates in Q3 2027. — [ONS Labour market transformation, Aug 2026](https://www.ons.gov.uk/employmentandlabourmarket/peopleinwork/employmentandemployeetypes/articles/labourmarkettransformationupdateonprogressandplans/august2026)
- The first official statistics in development on flows (hires, separations, job-to-job), from a firm and worker perspective, were planned for November 2026. The descriptions mention industry, not occupation. — [ONS LFS quality update, Oct 2026](https://www.ons.gov.uk/employmentandlabourmarket/peopleinwork/employmentandemployeetypes/articles/labourforcesurveyqualityupdate/october2026)
- About 4,000 fewer records were linked between LFS waves for April–June 2026, which shrinks the longitudinal sample for flow estimates. — [ONS LFS quality update, Oct 2026](https://www.ons.gov.uk/employmentandlabourmarket/peopleinwork/employmentandemployeetypes/articles/labourforcesurveyqualityupdate/october2026)
- TLFS Core Wave 1 return rate was 39.9% in April–June 2026, up from 37.1% in January–March 2026. The longitudinal Waves 1–5 return rate was 36.7%, up from 33.0%. The GB LFS response rate fell to 22.8% (excluding imputed cases), down 2.3 pp, because telephone interviewers were wrongly allocated to the TLFS. — [ONS Aug 2026 update](https://www.ons.gov.uk/employmentandlabourmarket/peopleinwork/employmentandemployeetypes/articles/labourmarkettransformationupdateonprogressandplans/august2026), as summarised by search. The response-rate numbers were not seen verbatim on the fetched page.
- TLFS timeline: the July 2026 readiness assessment said it was not yet time to switch, and TLFS research outputs are paused. A January 2027 progress check and a Q1 2027 transition plan follow. July 2027 is the decision point, with November 2027 the most likely transition. The LFS runs in parallel until then. Collecting high-quality SOC and SIC codes "remains a key challenge". — [ONS Aug 2026](https://www.ons.gov.uk/employmentandlabourmarket/peopleinwork/employmentandemployeetypes/articles/labourmarkettransformationupdateonprogressandplans/august2026)
- LFS labour market statistics carry the badge "official statistics in development". — [ONS LFS quality update, Oct 2026](https://www.ons.gov.uk/employmentandlabourmarket/peopleinwork/employmentandemployeetypes/articles/labourforcesurveyqualityupdate/october2026)
- Gomes (Bank of England working paper 2009; Labour Economics 2012) uses LFS longitudinal data on job-to-job flows, separations by reason and inactivity flows, broken down by education rather than occupation. He finds job-to-job transition probabilities are strongly procyclical and useful for judging labour market tightness. — [BoE WP](https://www.bankofengland.co.uk/-/media/boe/files/working-paper/2009/labour-market-flows-facts-from-the-united-kingdom.pdf); [Labour Economics](https://www.sciencedirect.com/science/article/abs/pii/S0927537111000868)
- The Bank of England says job-to-job moves move inversely with unemployment because growing firms poach workers in tight markets, and that falling job-to-job flows can point to weaker pay growth. — [BoE MPR Jan 2020 In focus](https://www.bankofengland.co.uk/monetary-policy-report/2020/january-2020/in-focus-the-labour-market)
- ONS has published LFS-based labour market flows articles before, for example February 2018. — [ONS Labour market flows Feb 2018](https://www.ons.gov.uk/employmentandlabourmarket/peopleinwork/employmentandemployeetypes/articles/labourmarketflows/february2018)
- Resolution Foundation's Labour Market Outlook is a think-tank source on flows and tightness. Its occupation-level content was not checked. — [RF LMO Q3 2025](https://www.resolutionfoundation.org/app/uploads/2025/08/LMO-Q3-2025-V2.pdf)

### Inferences
- **Why it is revealed:** a job-to-job move is a completed transaction. Another employer actually hired the worker, usually at higher pay. Rising churn alongside rising relative pay in an occupation suggests employers are bidding workers away from each other.
- **Data recipe** **[unverified: from prior knowledge; check variable names in UKDS documentation]**:
  - The LFS two-quarter longitudinal datasets (UKDS, End User Licence, free with registration, quarterly from about 2001) carry SOC at 4 digits (SOC10M / SOC20M) in both quarters and a "months with current employer" variable (EMPMON).
  - Job-to-job movers are people employed in both quarters with EMPMON under 3 months in quarter 2.
  - Quit vs. dismissal comes from the reason for leaving the last job (REDYLFT / RESTMR-type variables).
  - The five-quarter datasets give annual transitions.
  - The full 4-digit SOC and region versions may only be available under Special Licence or the Secure Lab.
  - Tenure distribution by SOC is available from quarterly LFS/APS: the share with under 12 months' tenure is a "new hires" rate.
- **Sample size** is the binding constraint. Two-quarter files hold about 30–40k working-age persons per quarter before the collapse in response. At 4-digit SOC this is unusable, so aggregate to 2- or 3-digit SOC and pool several years. Use 2011–2019 as a cleaner baseline, and treat 2020–2026 as noisy because of COVID mode changes and the response-rate collapse.
- **SOC break:** LFS switched to SOC 2020 in 2021 Q1. ONS dual-coding or lookup files are needed to bridge it.
- **Alternative that avoids the LFS:** LEED/PAYE RTI payroll flows from ONS would be administrative (revealed, large sample) but are by industry, not occupation, because RTI does not record occupation. This is a structural limitation.

### Gaps
- Exact UKDS study numbers and current licence tier for the 2-quarter and 5-quarter files with 4-digit SOC were not verified.
- No UK paper was found that computes job-to-job flows by detailed occupation as a scarcity indicator. One may exist (for example Resolution Foundation work on job switching, or Bank Underground blogs) but was not located.
- It was not checked whether the November 2026 LEED flows release appeared on schedule.

---

## 3. Age profile and retirement cliff (Census 2021, LFS/APS)

### Takeaway
Census 2021 (England and Wales) gives occupation by 5-year age band at 4-digit SOC 2020 for 27.8m workers. This is the best cross-section of the "retirement cliff" (share aged 50+, 60+, 65+). Comparing with 2011 is hard because 2011 used SOC 2010.

### Cited Findings
- Census 2021 table **RM102 "Occupation by age"** goes down to 4-digit SOC (with 3-, 2- and 1-digit included), with age on Census Day, 21 March 2021. It is distributed via the UKDS / Census statistics portal. — [UKDS RM102](https://statistics.ukdataservice.ac.uk/es/dataset/england-and-wales-census-2021-rm102-occupation-by-age)
- ONS published Census 2021 data on people aged 16+ in employment by age and sex at 4-digit SOC, for England and Wales, in 5-year bands with 16–19 and 65+ shown separately. — [ONS "How many people do my job?" related data](https://www.ons.gov.uk/employmentandlabourmarket/peopleinwork/employmentandemployeetypes/articles/howmanypeopledomyjob/2023-05-31/relateddata)
- Commissioned table **CT21_0332** gives 4-digit occupation by age for residents in employment by area of workplace (xlsx). — [ONS ad hoc CT21_0332](https://www.ons.gov.uk/peoplepopulationandcommunity/populationandmigration/populationestimates/adhocs/2330ct210332census2021)
- ONS "The occupations most dependent on older and younger workers" (31 May 2023):
  - Elected officials: just over half are aged 60+.
  - Farmers: 42% are 60+ and 29% are 65+, against about 11% of all workers aged 60+ and 4.3% aged 65+.
  - Half of HGV drivers are 50+.
  - 76% of B&B owners are 50+.
  - Over half of care escorts are 60+.
  - 28% of undertakers and mortuary assistants are 60+.
  - Upholsterers and glass/ceramic makers are about 47–49% aged 50+.
  - Youngest occupations: waiters (50% aged 16–24) and data analysts (about half under 35).
  - ONS says occupation data are not comparable with 2011 because 2011 used SOC 2010.
  — [ONS article](https://www.ons.gov.uk/employmentandlabourmarket/peopleinwork/employmentandemployeetypes/articles/theoccupationsmostdependentonolderandyoungerworkers/2023-05-31)
- Census 2021 occupation by local area, working pattern, employment status and disability is also published. Employment status gives a self-employed split by occupation, which fills a gap in ASHE. — [ONS dataset](https://www.ons.gov.uk/employmentandlabourmarket/peopleinwork/employmentandemployeetypes/datasets/occupationsofthoseinemploymentbylocalareaworkingpatternemploymentstatusanddisabilitystatusenglandandwalescensus2021)

### Inferences
- **Why it is revealed:** age structure is a demographic fact, not an opinion. A high 55+ share with a low under-25 share means future outflows (retirement) will exceed the visible inflow. That is a forward-looking supply risk based on observed stocks rather than forecasts.
- **How to plug in:** compute by 4-digit SOC 2020, using RM102 or the Nomis equivalent: (a) share aged 55+ or 60+; (b) a replacement ratio, the under-30 count divided by the 55+ count; (c) the self-employed share, using the employment-status table. Cross with ASHE pay growth. "Old, few young, and real pay rising" is a candidate shortage.
- **2011 to 2021 comparison** **[unverified]**: options are (i) use Census 2011 table DC6110EW or similar (occupation by age, SOC 2010) at 2- or 3-digit with an ONS SOC 2010–2020 lookup; or (ii) cohort-track with APS (Nomis, free) annual occupation by age band at 2-digit SOC. The APS/LFS occupation-by-age series runs annually from 2004 but has small samples and suffers from LFS degradation after 2023.
- **Bias:** Census 2021 took place during the COVID lockdown, with furlough affecting how occupation was recorded. ONS flagged this caution for occupation and industry outputs [unverified in this session]. It is a single snapshot. Scotland ran its census in 2022 and Northern Ireland separately.

### Gaps
- The Nomis dataset ID for Census 2021 occupation by age at 4 digits was not confirmed. RM102 is confirmed via the UKDS portal.
- No official SOC 2010-to-2020 bridged age profile for 2011 vs 2021 was found.

---

## 4. Training pipeline and professional registers (stock and flow of qualified supply)

### Takeaway
Of the registers checked, the strongest free time series come from the NMC (nurses, midwives and nursing associates: twice-yearly joiners and leavers by country and by UK-trained vs internationally trained) and from DfE school workforce data (teacher leavers and vacancies by subject, 2010/11–2025/26). DfE apprenticeship starts by standard (England) are free. Gas Safe, CSCS and ECS/JIB card holders have no public time series; only scattered counts exist.

### Cited Findings
- **NMC register:**
  - 867,935 professionals on the register at March 2026.
  - 10,961 internationally educated professionals joined in 2025/26.
  - Press reports 30,323 leavers in the year.
  - 28,789 left in the year to 31 March 2025 (3.5% of the register), and international professionals made up 39.1% of new joiners in 2024–25.
  - The register stood at 860,801 at 30 Sept 2025, and 2,710 international professionals left in the six months to that date (+5.3% year on year).
  - The NMC says annual reports are more reliable than mid-year reports for joiners, because graduates join late in the year. "Joiners" counts only first-time registrants, so joiners, leavers and totals do not reconcile.
  - Reports are free PDFs (with data tables) by UK country, published each March and September.
  — [NMC registration statistics](https://nmc.org.uk/about-us/reports-and-accounts/registration-statistics/); [Annual data report March 2025](https://www.nmc.org.uk/globalassets/sitedocuments/data-reports/march-2025/annual-data-report-march-2025.pdf); [Leavers 2024–25](https://www.nmc.org.uk/globalassets/sitedocuments/data-reports/march-2025/professionals-who-left-the-nmc-register-in-2024-2025.pdf); [UK data report Sept 2025](https://www.nmc.org.uk/globalassets/sitedocuments/data-reports/september-2025/data-report-uk-web.pdf); [2026 UK report](https://www.nmc.org.uk/globalassets/sitedocuments/data-reports/2026/0184ca-data-report-uk-web.pdf); [Nursing in Practice](https://www.nursinginpractice.com/latest-news/more-than-30000-professionals-leave-nmc-register-in-a-year/)
- **Teachers (England):**
  - School Workforce Census, Nov 2025: 38,632 FTE qualified teacher leavers (2,100 fewer than 2024).
  - Leaver rate of 8.5%, the lowest outside the pandemic years (per a Parliamentary summary).
  - Vacancy rate of 0.4% (about 1,600 posts, down from 2,200 in Nov 2024 after a Nov 2023 peak).
  - 984,600 FTE staff, 47% of them teachers.
  - Median teacher pay £51,048 (+4%).
  - 32,576 initial teacher training (ITT) entrants in Autumn 2025 (+13%).
  - A teacher-vacancies-by-subject dataset covers 2010/11–2025/26 and is free on Explore Education Statistics.
  — [DfE School workforce in England 2025](https://explore-education-statistics.service.gov.uk/find-statistics/school-workforce-in-england/2025); [Teacher vacancies by subject](https://explore-education-statistics.service.gov.uk/data-catalogue/data-set/e2c2091b-bf6d-4ce0-837f-bcb93d279756); [Teacher vacancies school-level](https://explore-education-statistics.service.gov.uk/data-catalogue/data-set/e70db0c4-e346-413b-a238-05a81a6087a9)
- **Apprenticeships (England):** DfE Explore Education Statistics has starts, achievements and enrolments by standard title, level, age (under 22 / 22+), sector subject area and employer size. Several series exist: 2015/16–2020/21, 2017/18–2022/23, and a 2025/26 time series by level and standard. A learner starting more than one apprenticeship is counted more than once. — [Standard title & enterprise characteristics](https://explore-education-statistics.service.gov.uk/data-catalogue/data-set/f38e03f3-948f-4884-8dd1-5f494fd35db8); [Starts by detailed level and standard, under/over 22](https://explore-education-statistics.service.gov.uk/data-catalogue/data-set/67dca34b-4cae-492e-aa8d-6276d2a9e5d1); [Apprenticeships 2023/24](https://explore-education-statistics.service.gov.uk/find-statistics/apprenticeships/2023-24/explore)
- **Gas Safe Register:** no official annual time series was found.
  - Over 121,000 registrations at the 2009 launch. — [Builders Merchants News](https://www.buildersmerchantsnews.co.uk/Gas-Safe-Register-exceeds-expectations-/32281)
  - About 132,000 engineers (undated). — [Construction Index](https://www.theconstructionindex.co.uk/news/view/capita-re-selected-to-manage-gas-safe-register)
  - About 155,653 unique engineers and 80,014 businesses in a 2024 tender notice. — [Find a Tender 2024](https://www.find-tender.service.gov.uk/Notice/003347-2024)
  - The numbers are inconsistent, and a figure of "+12% since 2022" from a blog is unreliable.

### Inferences
- **Why it is revealed:** registration costs money (annual fees), and practising requires it. The register stock is a hard count of legally able supply. Leavers are a revealed exit decision, and international joiners mean employers paid to recruit abroad. Apprenticeship starts reveal employers committing wages and training time.
- **How to plug in:**
  - Map register occupations to SOC: NMC to 2231/2232/2237 (SOC 2020 nursing and midwifery codes; verify) and teachers to 2312–2316.
  - For public-sector occupations where pay cannot signal scarcity, use register net flow, leaver rate and international-recruit share as the scarcity indicator instead of pay.
  - Apprenticeship standards map roughly to 4-digit SOC; the Institute for Apprenticeships occupational maps carry SOC codes [unverified]. Compute starts per 1,000 employed in that SOC as an inflow rate, compared with the 55+ stock from section 3.
- **Other registers to check** **[unverified: from prior knowledge; not checked this session]**:
  - GMC: its "data explorer" gives free annual registered doctors and joiners/leavers.
  - HCPC: register by profession, with periodic data downloads.
  - Social Work England.
  - SRA: solicitor population data, monthly.
  - GDC (dentists), GPhC (pharmacists), RCVS (vets, annual "Facts" report).
  - NHS England NHS Workforce Statistics: monthly FTE by staff group, plus quarterly joiner/leaver turnover data, free. This is the key revealed series for NHS occupations.
  - HESA: graduates by subject (free open data from about 2014/15).
  - UCAS: acceptances by subject, a pipeline measure.
- **Biases:** register counts include people registered but not practising, such as nurses working in non-nursing jobs. Registers measure the qualified stock, not hours supplied. Policy changes, such as international recruitment drives or NMC rule changes, shift flows independently of demand. Teacher vacancies are recorded in an administrative census but are still a vacancy (stated-demand) measure; leavers and ITT entrants are the revealed parts.

### Gaps
- No public time series was found for CSCS cards, ECS/JIB electrician cards, or Gas Safe annual counts. These may need FOI requests or industry body contacts.
- GMC, HCPC, SRA and NHS England series were not verified this session.

---

## 5. Wait times and lead times as rationing signals

### Takeaway
Administrative wait-time data, as opposed to surveys, is strong where the state is the provider: DVSA driving tests, NHS waiting lists (RTT, referral to treatment), and GP appointments. Each reflects examiner or clinician supply against demand when prices are fixed. Private-trade lead times (FMB, Checkatrade, Rated People) are survey or proprietary data. No hard public wait-time data was found for vets.

### Cited Findings
- **DVSA practical car tests:**
  - DVSA introduced a median booking-to-test wait on 18 June 2026: 9.7 weeks GB-wide for May 2026, with Scotland at 13.6 weeks and London at 11.7 weeks (as reported by a secondary site).
  - Average waits were 21.2 weeks in January 2026 and 22 weeks in September 2025 (NAO).
  - DVSA does not expect to reach its 7-week target until November 2027.
  - The September 2026 DVSA bulletin reports record test volumes in August 2026, falling waits, and new availability data by centre.
  - Medians and means are not comparable with each other.
  — [DVSA bulletin](https://content.govdelivery.com/accounts/UKDVSA/bulletins/428ef3a); [NAO press release](https://www.nao.org.uk/press-releases/watchdog-urges-dvsa-to-address-driving-test-delay-backlog-and-cut-waiting-times/); [passrates.uk (secondary)](https://passrates.uk/guide/dvsa-median-wait-times-explained); [Transport Committee](https://committees.parliament.uk/work/8622/driving-tests-availability/publications/)
- **[unverified: from prior knowledge]**
  - NHS England publishes monthly RTT waiting lists by treatment function (specialty) and provider (free CSV, from 2007). Specialty waits are an indirect proxy for consultant supply by specialty, which maps to SOC 2211/2212 sub-specialties only loosely.
  - NHS Digital "Appointments in General Practice" (monthly, from about 2018) includes time from booking to appointment and staff type (GP, nurse, other). Rising "28+ days" shares could proxy GP and practice-nurse scarcity.
  - The FMB State of Trade Survey (quarterly) reports builders' difficulty recruiting by trade. It is a stated survey and should be excluded or used only as a check.
  - Checkatrade and Rated People data are proprietary, appear only through press releases, and are not reproducible.

### Inferences
- **Why it is revealed:** when price is fixed (NHS free at point of use, DVSA fixed test fee), excess demand shows up as queues. Queues are measured administratively, not reported as opinion.
- **How to plug in:** use as a supplementary scarcity panel for specific public-sector or price-capped occupations:
  - Driving examiners: no separate SOC 2020 code is known; they likely sit within 3562 or similar [unverified]. Driving instructors are SOC 8215 (2010) / 8232? [unverified].
  - GPs: SOC 2211.
  - Hospital specialties.
  - Normalise as waiting time relative to the 2015–2019 average.
- **Biases:** queues reflect demand shocks, such as post-COVID test backlogs and an ageing population for NHS care, as well as supply. Bots and resale inflated DVSA bookings. Policy capacity decisions (examiner recruitment, overtime) shift waits. Queues signal provider-capacity scarcity, which is not one-to-one with an occupation.

### Gaps
- NHS RTT, GP appointments and vet wait data were not verified this session.
- No hard data was found on tradesperson lead times. All sources found are surveys or proprietary.

---

## 6. Business formation and self-employment

### Takeaway
Companies House offers a free monthly bulk snapshot of live companies with SIC codes and incorporation dates, which can be used to count incorporations by SIC, such as 43210 electrical installation. It excludes dissolved companies, so historical counts are biased toward survivors. ONS Business Demography (IDBR) gives births by SIC. Census and LFS give self-employment by occupation.

### Cited Findings
- The Companies House Free Company Data Product is a monthly snapshot of live companies in zipped CSV files, including SIC codes. It excludes dissolved companies. It is updated within about 5 working days of month-end. — [Companies House data products](https://www.gov.uk/guidance/companies-house-data-products); [FAQ](https://resources.companieshouse.gov.uk/infoAndGuide/faq/publicDataProduct.shtml); [FOI response](https://www.gov.uk/government/publications/companies-house-foi-responses-january-to-june-2022/a-list-of-small-and-medium-sized-enterprises-sme-in-the-uk); [London Datastore](https://data.london.gov.uk/publisher/companies-house)
- SIC codes are self-selected at incorporation and often not updated. — [Scoris guide (secondary)](https://scoris.eu/blog/companies-house-data-guide/)
- Census 2021 publishes occupation by employment status (employee vs self-employed) for local areas. — [ONS dataset](https://www.ons.gov.uk/employmentandlabourmarket/peopleinwork/employmentandemployeetypes/datasets/occupationsofthoseinemploymentbylocalareaworkingpatternemploymentstatusanddisabilitystatusenglandandwalescensus2021)
- **[unverified: from prior knowledge]**
  - The Companies House REST API (free key) has an advanced search that filters by SIC code and incorporation date range. It includes dissolved companies, which fixes the survivorship bias, but it is rate-limited at about 600 requests per 5 minutes.
  - Companies House publishes quarterly "Incorporated companies in the UK" official statistics, possibly with a broad SIC breakdown.
  - ONS "Business demography, UK" (annual, IDBR) gives births, deaths and survival by SIC at 4 digits.
  - LFS/APS self-employment by SOC (via Nomis) is free at 1–2-digit SOC.

### Inferences
- **Why it is revealed:** forming a firm costs money and risk. A surge in sole-trader or company formation in a trade SIC means workers expect enough paying demand to go independent. In trades this is a direct response to high day rates, and it also counters ASHE's lack of self-employed coverage.
- **How to plug in:**
  - Build monthly incorporations by 5-digit SIC (2010–2026) from the API or the snapshot plus the dissolved companies product.
  - Map trade SICs to SOCs: 43210 electrical to 5241; 43220 plumbing and heating to 5314/5315 [unverified codes]; 86210 GP practice to 2211.
  - Compute formations relative to the all-SIC trend.
  - Caveats: many sole traders are not incorporated (they file HMRC Self Assessment only). Tax-motivated incorporation, such as IR35 and dividend tax changes, creates waves unrelated to demand. SIC is not occupation.

### Gaps
- Companies House official incorporation statistics and ONS business demography were not verified this session.
- No HMRC Self Assessment self-employment-by-trade time series was confirmed.

---

## 7. Immigration flows as revealed employer demand (sponsored work visas by occupation)

### Takeaway
The Home Office publishes sponsored work visa applications (Occ_D01) and grants (Occ_D02) by SOC 2020 occupation and industry, free, quarterly, to year ending December 2025 (with a SOC 2010 legacy file to March 2024). Sponsorship requires employer licence fees, Certificate of Sponsorship (CoS) fees and the Immigration Skills Charge, so these counts are strongly revealed demand. They are also shaped heavily by policy, such as eligibility lists and salary thresholds.

### Cited Findings
- The "Sponsored work visas by occupation and industry" dataset is in the Immigration system statistics data tables. The current file (SOC 2020) runs to year ending December 2025 and has Occ_D01 for entry clearance applications and Occ_D02 for grants. A SOC 2010 version (entry clearance, to year ending March 2024) remains available. — [Home Office immigration system statistics data tables](https://www.gov.uk/government/statistical-data-sets/immigration-system-statistics-data-tables#sponsored-work-visas-by-occupation-and-industry)
- A parliamentary answer (Oct 2025) confirms Occ_D02 as the source for visa grants by occupation, for example care workers and social workers. — [Westminster Brief PQ](https://westminsterbrief.co.uk/archive/pq/77553); [care workers PQ](https://westminsterbrief.co.uk/archive/pq/72650)
- The older "managed migration datasets" page is superseded. — [gov.uk](https://www.gov.uk/government/statistical-data-sets/managed-migration-datasets)
- **[unverified: from prior knowledge]**
  - The Home Office also publishes CoS used by occupation for in-country (extension and switching) cases, in the "Sponsored work visas by occupation" tables, possibly Occ_D03 or similar.
  - Major policy shifts that break the series include: the end of free movement in January 2021; care workers added in February 2022; the end of dependants for care workers in March 2024; the salary threshold raise to £38,700 in April 2024; and the July 2025 white paper that closed overseas care-worker recruitment and raised the skill level to RQF 6.

### Inferences
- **Why it is revealed:** the employer pays a licence fee, a CoS fee and an Immigration Skills Charge of about £1,000 per year per worker for medium and large sponsors (rising in 2025 [unverified]), plus legal costs. Paying this is costly evidence that domestic hiring at the going wage failed.
- **How to plug in:**
  - Compute grants per 1,000 employees (ASHE headcount) by 4-digit SOC 2020 for 2021–2025, and the change.
  - Occupations with high and rising sponsored inflow plus flat real pay suggest employers substituting migration for pay rises. This could explain why pay fails to signal scarcity, for example in care and nursing.
  - Include this as a separate "external supply" indicator.
- **Biases:** eligibility rules determine which occupations can appear at all. Rule changes create step changes. Care-sector abuse and visa revocations inflate counts. Sponsorship reflects demand at the regulated salary floor, not market clearing.

### Gaps
- The exact list of occupation tables (in-country vs entry clearance), and whether there is a quarterly breakdown by region, were not verified.

---

## Summary of verification status (for report writer)
- **Confirmed this session:** ASHE T14 scope and years; MAC "total hours" indicator; LFS/TLFS status and LEED flows plan; Census RM102 and ONS older-workers findings; NMC register figures; DfE teacher workforce and apprenticeship datasets; DVSA waits; Companies House bulk product; Home Office Occ_D01/D02.
- **Not confirmed (leads only):** ASHE sub-table 14.11 numbering; LFS longitudinal variable names and licence tiers; GMC/HCPC/SRA/NHS England/RTT/GP appointments series; Companies House API search and official incorporation statistics; ONS business demography; precise SOC mappings.
- **No public data found:** CSCS cards, ECS/JIB cards, Gas Safe annual series, vet waits, tradesperson lead times (surveys or proprietary only).
