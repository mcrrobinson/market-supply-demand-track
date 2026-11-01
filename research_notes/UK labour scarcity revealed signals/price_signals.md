# Price-based revealed signals of UK labour scarcity (beyond ASHE)

Scope note: about 15 searches and fetches, run on 2026-11-01. Each claim has its source inline. Where something comes from the researcher's background knowledge and was not checked this session, it is marked **[unverified]** and sits under Inferences or Gaps, not Cited Findings.

## 1. ONS CPI/CPIH item-level indices and price quotes for labour-intensive services

### Takeaway
Yes. ONS publishes free monthly CSV price quotes and item / consumption-segment indices, with regional (NUTS1) detail. It is the best free, revealed, consumer-side price series for labour-intensive services such as hairdressing, trades and pet grooming. From March 2026 quote-level microdata is withheld only for COICOP Divisions 1–2 (food, alcohol, tobacco), so the service items this project needs should remain available. Use it as **relative service price growth (item minus CPIH)**, not as a level. Treat it as a scarcity signal only after allowing for Baumol cost-disease effects and for minimum wage (NLW) uprating.

### Cited Findings
- The dataset is now called "Consumer price inflation consumption segment indices and price quotes" (formerly "item indices and price quotes"). It contains monthly price-quote CSVs (~8–20 MB each), consumption-segment indices, item indices (latest listed Jan 2025; series from 2005), aggregated microdata (XLSX), and CPI/CPIH classification frameworks for 2017–2026. Geography is NUTS1 (e.g. South East, West Midlands, Wales). Latest edition is September 2026 (released 21 Oct 2026; next 18 Nov 2026). Free download. — [ONS dataset page](https://www.ons.gov.uk/economy/inflationandpriceindices/datasets/consumerpriceindicescpiandretailpricesindexrpiitemindicesandpricequotes)
- ONS describes these files as research data, "not accredited official statistics", to be used with caution. Six item indices are suppressed for confidentiality. — [ONS dataset page](https://www.ons.gov.uk/economy/inflationandpriceindices/datasets/consumerpriceindicescpiandretailpricesindexrpiitemindicesandpricequotes)
- From March 2026, individual price quotes for COICOP Divisions 1 and 2 are no longer released, because scanner data are combined with local collection there. Consumption-segment indices continue. ONS is adding regional consumption-segment indices, weights, and counts of manually collected marker codes (sales, recoveries), with more outputs planned from summer 2026. — [ONS dataset page](https://www.ons.gov.uk/economy/inflationandpriceindices/datasets/consumerpriceindicescpiandretailpricesindexrpiitemindicesandpricequotes)
- The 2026 basket has 760 items (27 added, 19 removed). **Pet grooming** was added as "a growing service which is representative of optional treatments for pets as opposed to vet provided services". The existing basket already includes annual vet booster vaccinations ("health checks"). — [ONS basket 2026 article](https://www.ons.gov.uk/economy/inflationandpriceindices/articles/ukconsumerpriceinflationbasketofgoodsandservices/latest); [2026 PDF](https://www.ons.gov.uk/economy/inflationandpriceindices/articles/ukconsumerpriceinflationbasketofgoodsandservices/2026/pdf)
- Search results indicated an ONS MM23 time series for hairdressing for men and children (series ID L7TI, as surfaced by search; title not confirmed by fetch). — [ONS time series L7TI](https://ons.gov.uk/economy/inflationandpriceindices/timeseries/l7ti/mm23)
- The full item list for each year (item IDs, descriptions, COICOP mapping, weights) is published as a separate dataset. — [ONS basket of goods and services dataset](https://www.ons.gov.uk/economy/inflationandpriceindices/datasets/consumerpriceinflationbasketofgoodsandservices)
- Prior use of the quote microdata: Bunn & Ellis (BoE Quarterly Bulletin 2009) analysed individual UK CPI/RPI price quotes for price-setting behaviour. — [BoE QB 2009 Q1](https://www.bankofengland.co.uk/quarterly-bulletin/2009/q1/price-setting-behaviour-in-the-uk-a-microdata-approach). A BoE survey of about 700 firms found labour costs were the biggest driver of price rises. — [BoE WP 2010](https://www.bankofengland.co.uk/working-paper/2010/new-insights-into-price-setting-behaviour-in-the-uk). Zhou & Dixon (Cardiff, 2018) used CPI microdata and modelled services as a Taylor-contract sector. — [Cardiff ORCA](https://orca.cardiff.ac.uk/id/eprint/118831/)
- One search snippet suggested an ONS table listed "Fees charged by plumbers, electricians, carpenters and decorators". Grepping the 2026 basket PDF did not confirm it was added or removed. **Treat as unverified.** — [ONS basket 2026 PDF](https://www.ons.gov.uk/economy/inflationandpriceindices/articles/ukconsumerpriceinflationbasketofgoodsandservices/2026/pdf)

### Inferences
- **Candidate item → SOC 2020 mapping** [item names unverified; check them against the item-list CSV for each year]:
  - Men's haircut / barber items → 6222 Hairdressers and barbers
  - Women's cut-and-blow-dry → 6222
  - Beauty treatments (manicure, eyebrow) → 6223 Beauticians [unverified]
  - Plumber / electrician / decorator labour charges (COICOP 04.3.2 "services for maintenance and repair of the dwelling") → 5314 Plumbers, 5241 Electricians, 5323 Painters and decorators, 5316 Carpenters
  - Car service / MOT / labour (07.2.3) → 5231 Vehicle technicians
  - Dry cleaning / laundry (03.1.4) → 9234 or similar [verify SOC]
  - Domestic cleaning (05.6.2) → 9223/9229 cleaners [verify]
  - Childminder / nursery fees (12.4) → 6116 Nursery nurses, 6114 Childminders [verify codes]
  - Vet fees / pet grooming → 2240 Veterinarians, 6129 Animal care
  - Window cleaner → 9232 [verify]
  - Takeaway / delivery charges → 8214 Delivery drivers
- **How to plug in:**
  1. Download the item indices CSVs (2010–2025 or later) and pull the service items.
  2. Compute log(item index) − log(CPIH all-items) cumulated over 2011–2025, the same window and deflator the project already uses for ASHE.
  3. Join to SOC 2020 4-digit codes through a hand-built crosswalk.
  4. Plot "consumer price premium growth" against "ASHE real pay growth" for the same SOC. If price grew faster than ASHE pay, either self-employed or owner earnings are outrunning employee pay (the barber case), or margins and other costs rose.
  5. Price quotes give regional dispersion (NUTS1) and price-level medians. Median quote £ × assumed jobs per hour gives a "price × throughput" ceiling on revenue per hour, which can be compared with the ASHE employee median.
- **Baumol caveat:** Labour-intensive services with flat productivity mechanically inflate faster than CPIH even with no scarcity, because wages economy-wide pull their prices up. Better scarcity tests:
  - (a) service price growth minus *economy-wide average earnings growth*, not minus CPIH;
  - (b) the *acceleration* or change relative to the service's own 2011–2019 trend;
  - (c) a cross-section ranking among similar labour-intensive services. A haircut vs plumber gap is informative because both are Baumol-type.
  - The NLW confound is large for haircuts, cleaning and childcare. Control with each item's NLW "bite" share.
- Childcare fees are increasingly policy-set (government-funded hours from 2024–25), so they are weak revealed signals after that date [unverified detail].

### Gaps
- The exact item names and IDs for haircuts, plumber hourly rate, car servicing, window cleaning, dry cleaning and childminder were not confirmed this session. They are in the annual item-list dataset. Whether plumber/electrician fees are still a basket item in 2026 is unverified.
- Price quotes are not weighted and record prices, not hours or throughput. No ONS quantity data at item level was found.
- No UK study was found that explicitly uses CPI service item inflation as an occupational scarcity indicator.

## 2. Contractor / freelance day rates (IT, trades, construction)

### Takeaway
IT Jobs Watch gives free, skill-level contract day-rate medians from job adverts, with history back to the mid-2000s by UK region. They are advertised rates, so semi-stated, but closer to revealed than vacancy counts. For trades, the only systematic labour-price series are BCIS indices (subscription). The Hays/BCIS Site Wage Cost Index is built from actual site pay and is the most revealed of these. Checkatrade, MyBuilder and Rated People "cost guides" are unaudited marketing aggregates.

### Cited Findings
- IT Jobs Watch publishes per-skill/role pages (e.g. `/contracts/uk/<skill>.do`, `/contracts/london/...`, `/contracts/england/...`, regional pages) showing median daily rates with year-on-year comparisons. Example pages show medians around £525–£550/day for niche SAP/Informix roles, with YoY changes of −4% to +12%. — [IT Jobs Watch SAP PM trainer](https://www.itjobswatch.co.uk:443/contracts/uk/sap%20pm%20trainer.do); [Informix developer](https://www.itjobswatch.co.uk:443/contracts/england/informix%20developer.do); [Workday consultant, W Midlands](https://www.itjobswatch.co.uk:443/contracts/west%20midlands/workday%20consultant.do)
- After the April 2021 private-sector IR35 reform, many employers reported raising contractor pay. Construction firms had the largest share of rises above 20%, and 89.5% of firms that applied a blanket inside-IR35 approach reported higher contractor costs. This is survey (stated) evidence. — [Recruiter, Jan 2022](https://jobs.recruiter.co.uk/analysis/2022/01/rise-contractor-rates)
- BCIS calculates construction wage rates from national wage agreements. BCIS Dayworks gives hourly base rates for 50+ operative grades across building, electrical, heating/ventilation and plumbing. The BCIS Labour Cost Index tracks nationally agreed wage awards, usually updated annually. The separate Hays/BCIS Site Wage Cost Indices are "more volatile and faster to react to changes in market conditions". Data is subscription-only. — [BCIS news on site wages](https://bcis.co.uk/news/latest-movement-in-construction-site-wages/); [BCIS](https://www.bcis.co.uk/?p=10982)
- BCIS forecast the Labour Cost Index to rise 19% to Q4 2029, with annual growth slowing to 4.7% in Q1 2025. This is a forecast and is excluded from revealed data. — [Construction Management](https://constructionmanagement.co.uk/bcis-forecasts-17-building-costs-increase-over-next-five-years)
- Anecdotal bricklayer rates: a 2:1 gang at just under £50/hour (attributed to BCIS but unconfirmed), and forum quotes of £220–£250/day per bricklayer in 2024. — [Self-build](https://self-build.co.uk/?p=22582); [MyJobQuote](https://www.myjobquote.co.uk/questions/bricklayers-cost)

### Inferences
- **Join:** map IT Jobs Watch skill pages to SOC 2020 213x/214x codes (programmers 2134, IT business analysts 2133, etc.). Scrape the "rate trend" table annually, deflate by CPIH, and compare with ASHE real pay for the same SOC. A **contract/permanent premium ratio** (IT Jobs Watch publishes permanent salaries on parallel `/jobs/` pages) is a good scarcity proxy. Premium compression around April 2017 and April 2021 is an IR35 tax artefact, not a demand shift, so add dummy variables for those dates.
- Hays/BCIS site wages minus BCIS agreed-rate index = a "wage drift" measure. This is a classic revealed scarcity signal for bricklayers (SOC 5312), carpenters (5316), plasterers (5321) and others, if a subscription is available.
- Checkatrade, MyBuilder and Rated People cost guides could be scraped as snapshots, but methodology and history are opaque. Use them for cross-sectional level checks only.
- Hays, Randstad and Robert Walters salary guides are stated (survey or recruiter opinion). Treat them as low weight.

### Gaps
- No free historic API from IT Jobs Watch was confirmed. Scraping terms of use were not checked. ContractorUK / IPSE rate surveys were not checked this session.
- Hays/BCIS SWCI trade coverage, regional detail and start year were not verified (the RICS article link returned 404).
- The FMB State of Trade survey is a stated survey, so it was not pursued.

## 3. HMRC self-employment income (SPI / Self Assessment) and ONS self-employed income

### Takeaway
HMRC Personal Incomes Statistics (from the SPI sample of tax records) publish self-employment profit **by SIC 2007 industry group** (Table 3.9) and by income band (Table 3.10). They are free and annual, back to the 2000s, but cover industry, not occupation. Industry is coded from SA business descriptions. The latest summary found is tax year 2022–23. SPI microdata (Public Use Tape) is available to researchers via the UK Data Service [unverified access terms].

### Cited Findings
- Table 3.9, "Self-employment income assessable to tax", is broken down by SIC 2007 industry group. Table 3.10 covers all individuals with self-employment sources, including non-taxpayers, by income range. — [HMRC table 3.9 (2011-12 PDF)](https://assets.publishing.service.gov.uk/media/5a759f41ed915d6faf2b4690/table3-9-12.pdf); [table 3.10](https://assets.publishing.service.gov.uk/media/5a7c3117ed915d76e2ebbafd/table3-10-12.pdf); [2010-11 release page](https://www.gov.uk/government/statistics/self-employment-income-assessable-to-tax-2010-to-2011)
- Sole-trade and partnership income is assigned an industry using the business text descriptions on SA returns. — [HMRC 3.10 release](https://gov.uk/government/statistics/income-of-individuals-with-self-employment-sources-2010-to-2011)
- In tax year 2022–23, total self-employment income was £107bn (+0.2% year on year). A new table, "Income of individuals with self-employment income: 2022 to 2023", was published alongside (summary dated 12 March 2025). — [HMRC Personal Incomes 2022–23 summary](https://gov.uk/government/statistics/personal-incomes-statistics-for-the-tax-year-2022-to-2023/personal-incomes-statistics-2022-to-2023-summary-statistics)
- In 2020–21, self-employment income ranged from −12% (Arts, entertainment and recreation) to +28% (Wholesale and retail) by sector (Table 3.9). — [HMRC 2020–21 summary](https://gov.uk/government/statistics/personal-incomes-statistics-for-the-tax-year-2020-to-2021/personal-incomes-statistics-2020-to-2021-summary-statistics)
- SEISS statistics (2020–21) gave claims and amounts by sector and region. This is a one-off proxy for self-employed profit levels by industry. — [HMRC SEISS stats Dec 2021](https://www.gov.uk/government/statistics/self-employment-income-support-scheme-statistics-december-2021)

### Inferences
- **Join:** SIC 96.02 (Hairdressing and other beauty treatment) maps almost one-to-one to SOC 6222/6223. Construction SIC 43 (specialised trades) maps to SOC 531x/532x. Compare median or mean self-employed profit per person in SIC 96 with ASHE SOC 6222. The barber puzzle (£12.33/hr employee median vs ~£20 per cut) can be tested directly. Hours are missing, so divide by LFS self-employed usual hours for SOC 6222 to get profit per hour.
- Published Table 3.9 industry groupings may be coarser than the 2-digit level ("Other service activities" rather than 96.02) [unverified; check the xlsx].
- LFS (ONS) asks the self-employed about income only in limited ways. FRS / HBAI have self-employed income with occupation (SOC) but small samples. The Secure Research Service / UKDS gives the most SOC-level access [unverified; not researched in detail this session].

### Gaps
- The granularity of the latest Table 3.9 (number of SIC groups) and the most recent year (2023–24 may now be out) were not confirmed.
- Not verified: whether HMRC publishes self-employed income by occupation (believed no, since SA has no SOC field) and ONS LFS self-employment income outputs.

## 4. Price × throughput: utilisation and booking data for barbers, hairdressers and trades

### Takeaway
No public dataset on utilisation or booking rates was found. NHBF annual industry statistics (free PDFs) give strong context: about 57–63% of hair and beauty workers are self-employed, rising sharply since 2016. That is exactly the gap ASHE misses. Booking platforms (Fresha, Booksy, Treatwell) publish only PR "trend reports". Throughput would have to be assumed (cuts per hour) or inferred.

### Cited Findings
- NHBF annual industry statistics sheets for 2019, 2021, 2022, 2023 and 2024 are free PDFs. — [2021](https://www.nhbf.co.uk/documents/industry-statistics-2021-sheet/a5-industry-statistics-sheet-2021.pdf); [2022](https://www.nhbf.co.uk/documents/industry-statistics-2022-sheet/a5-industry-statistics-sheet-2022.pdf); [2023](https://www.nhbf.co.uk/documents/industry-statistics-2023-sheet/1a5-industry-statistics-sheet-2023.pdf); [2024](https://www.nhbf.co.uk/documents/industry-statistics-2024-sheet/a5-industry-statistics-sheet-2024.pdf); [NHBF research hub](https://www.nhbf.co.uk/about-the-nhbf/campaigning-for-you/industry-research-reports-and-statistics/)
- The 2021 sheet says 63% of hair and beauty workers are self-employed. The self-employed share in hairdressing and barbering rose from 48% (2016) to 57% (2017). — [NHBF 2021 sheet](https://www.nhbf.co.uk/documents/industry-statistics-2021-sheet/a5-industry-statistics-sheet-2021.pdf); [NHBF news Dec 2017](https://nhbf.co.uk/news/the-nhfs-2017-industry-statistics-show-big-rise-in-self)
- ICAEW cites NHBF at 58% self-employed (year unstated) and the January 2025 NHBF State of the Industry Survey: the shift to self-employment makes it hard to run a profitable employing salon. The "rent-a-chair" model is "increasingly significant". — [ICAEW industry profile](https://www.icaew.com/library/industry-profiles/hairdressing-and-beauty-treatment)
- NHBF's position is that chair renters are not employees of the salon. It is lobbying for clear employment-status criteria. — [HJi chair rental guide](https://www.hji.co.uk/latest/freelance-week-chair-rental/)
- In NHBF's 2014–15 Low Pay Commission evidence, the federation provides employer-side pay evidence for hairdressing. — [LPC consultation response NHF](https://assets.publishing.service.gov.uk/government/uploads/system/uploads/attachment_data/file/429684/LPC_consultation_response_NHF_2014-15.pdf)

### Inferences
- **Revealed "outside option" signal:** the rapid move from employment into chair renting (48% → 57–63%) is itself revealed behaviour. Self-employed earnings per hour exceed the employee wage, which is consistent with ASHE understating the market price of barber labour. Chair-rental fees (£/week) are a revealed price that the salon owner charges for the chair, so rent ≈ value of chair access. The worker's revealed outside earnings = cuts/hr × price × hours − rent.
- **Constructed proxy:** CPI haircut price quote (regional median) × assumed 2–3 cuts/hour × utilisation (unknown; sensitivity at 50–80%) − chair rent. Compare with the ASHE SOC 6222 median. Report it as a band, not a point.
- LFS self-employed headcount by SOC 6222 over time (rising share) can serve as a quantity-side companion.

### Gaps
- No Fresha / Booksy / Treatwell occupancy or utilisation statistics were found. No published UK chair-rental rate series was found (rates are only anecdotal in trade press). Utilisation data for tradespeople (lead times, booking backlogs) was not found. Checkatrade or FMB lead-time survey questions would be stated rather than revealed.
- The figures in the NHBF 2022–2024 sheets were not extracted.

## 5. Gig / platform surge pricing as real-time scarcity signals

### Takeaway
Surge pricing is conceptually the purest revealed scarcity price, but no public UK surge data exists. The evidence is anecdotal or comes from US academic studies. It is not a usable data source for the project, beyond noting that Uber raised London fares 10% in 2021 citing driver shortage.

### Cited Findings
- Uber's dynamic pricing raises fares where cars are scarce to attract drivers. In November 2021 Uber raised London prices 10% amid a driver shortage, saying more hiring would reduce surge. — [CNBC Nov 2021](https://www.cnbc.com/2021/11/11/uber-london-fares-rise-10percent.html); [Silicon UK](https://www.silicon.co.uk/e-management/jobs/uber-price-rise-427137)
- Warwick researchers (interviews, forums) found London and New York drivers coordinating log-offs to trigger surge. Surge is partly gameable. — [summary via Quintarelli blog](https://blog.quintarelli.it/?p=9909)
- Garg & Nazerzadeh (Management Science 2022) model surge's effect on driver earnings and strategies. A 2018 AEA paper found NYC hours supplied are ~18% higher when raining, consistent with surge raising supply. Neither study uses UK data. — [IDEAS/Management Science](https://ideas.repec.org/a/inm/ormnsc/v68y2022i5p3219-3235.html); [AEA 2018](https://topcat.aeaweb.org/conference/2018/preliminary/paper/QbB68d7d)

### Inferences
- A usable public proxy: London taxi tariff reviews (TfL) and CPI "taxi fares" item indices. These are regulated, so they are a weak signal. Platform-published per-trip earnings disclosures could be another source [not verified].
- Deliveroo/Uber Eats delivery fees are probably not separately visible in CPI. No UK research was found.

### Gaps
- No UK surge-multiplier dataset or Deliveroo dynamic-fee research was found. Any academic access would need a data-sharing agreement.

## 6. Pay premia: agency / locum / supply rates vs staff rates (public sector)

### Takeaway
Agency and locum premia are the strongest revealed shortage signal for sectors with policy-set pay. NHS trusts pay up to a cap of 55% above substantive rates, and frequent "break glass" breaches above the cap are themselves a scarcity measure. Data is fragmentary: trust annual accounts (agency spend), NHS England FOI releases on cap breaches, and RCN analysis. Schools spend ~£1.4bn/yr on agency supply, and a DfE framework gives indicative day costs.

### Cited Findings
- NHS England agency rules: price caps set in 2016 at 55% above basic substantive pay. Caps are a ceiling, not default rates. — [NHS England agency rules](https://www.england.nhs.uk/long-read/agency-rules/)
- Early impact: sample data showed an 18% fall in nursing agency prices and 13% in medical agency prices since October 2015, but cap overrides were frequent (one report cites ~47,000). — [King's Fund blog](https://www.kingsfund.org.uk/insight-and-analysis/blogs/impact-recent-caps-nhs-agency-staff-spend); [HFMA](https://hfma.org.uk/articles/temporary-fix)
- The 2015 impact assessment estimated savings of ~£200m for a 100% cap and £370m for a 55% cap. — [DH impact assessment](https://assets.publishing.service.gov.uk/government/uploads/system/uploads/attachment_data/file/468469/Impact_assessment_-_agency_rules.pdf)
- Trusts reported cap breaches weekly to NHS Improvement. NHS England / gov.uk FOI releases give breach counts by trust and week, use of the "break glass" clause, and shifts compliant vs in breach. These are dated (2016–2019). — [FOI: weekly breaches by trust since Jan 2016](https://www.gov.uk/government/publications/foi-weekly-breaches-of-agency-rules-by-trust-since-january-2016); [FOI: shifts compliant/in breach](https://www.gov.uk/government/publications/foi-agency-shifts-compliant-and-in-breach-of-the-price-caps); [FOI: break glass clause 2017](https://www.england.nhs.uk/wp-content/uploads/2019/10/FOI_Use_of_the_break_glass_clause_to_breach_pay_cap_on_agency_workers.pdf); [FOI: price caps data](https://gov.uk/government/publications/foi-agency-price-caps-data-and-qualitative-information)
- RCN analysis of trust data found most trusts' agency spend rose 2020–2023, about a quarter cut spend, and the average trust spend was ~£15.3m. — [RCN NHS agency spending](https://www.rcn.org.uk/employment-and-pay/Nursing-workforce-insights/NHS-agency-spending)
- Schools in England spend ~£1.4bn/yr on agency supply staff. The new DfE Supply Teachers and Education Recruitment framework caps agency daily supplier fees (e.g. £32/day admin, £34/day other roles, £36/day facilities). — [DfE Buying for Schools blog, Apr 2026](https://buyingforschools.blog.gov.uk/2026/04/29/a-better-deal-on-agency-supply-staff-what-the-new-supply-teachers-and-education-recruitment-framework-means-for-schools-and-trusts/)
- A DfE framework benefits report gives estimated cost to school per day of £218 (primary), £291 (secondary) and £270 (special). Not fully verified. — [DfE supply framework benefits report](https://dera.ioe.ac.uk/id/eprint/42220/1/Supply%20teachers%20framework%20benefits%20report%20-%20GOV.UK.pdf)
- NEU (advocacy) claims agencies serve 93% of schools with markups often over 90%. — [NEU Stop the agency rip-off](https://neu.org.uk/latest/library/stop-agency-rip)

### Inferences
- **Agency premium index:** (agency hourly charge ÷ AfC/teacher scale equivalent) by staff group (nurses SOC 2231, doctors 2211, teachers 2314/2315, social workers 2461), plus the agency share of total pay bill (trust accounts / NHS Digital workforce and financial returns). Rising agency share or premium, when the substantive pay is policy-set, is a revealed excess-demand signal. It complements the project's flag that public-sector ASHE pay is policy-set.
- **Better NHS series** [unverified, not fetched this session]: NHS England monthly "bank and agency" spend in provider finance returns. NHS Digital's NHS Workforce Statistics include FTE but not agency rates. Trust board papers report agency % of pay bill.
- **Overtime and shift premia:** ASHE itself reports overtime pay and "shift premium payments" as components of gross weekly pay by SOC (ASHE Table 14/15 style, "overtime pay" and "incentive pay") [unverified table numbers]. The share of overtime in pay by occupation is a cheap revealed signal already within the project's data source. Rising overtime hours × premium means employers are paying to stretch existing staff rather than hire.
- **Locum doctors:** BMA rate cards are stated (union-recommended). Actual rates come only from FOIs or the NHS Improvement medical locum cap tables.

### Gaps
- No current (2024–26) NHS agency price-cap breach series or national agency spend total was retrieved. Whether NHS England publishes it regularly is unconfirmed. No systematic supply-teacher day-rate time series was found (only union surveys and the DfE framework). Social-care agency rates (Skills for Care) were not researched.
