# Intermediary and attention signals of UK labour scarcity by occupation

Scope note: these notes cover signals that come from the market *around* workers: recruiters, agencies, platforms, search behaviour, education choices, and a few unusual proxies. Each section follows the template (Takeaway / Cited Findings / Inferences / Gaps). Every item is tagged:
- **[REVEALED]**: money spent or an action taken.
- **[STATED]**: survey or opinion.
- **[HYBRID]**: an action, but filtered through self-report or a platform's own processing.
- **[SPECULATIVE]**: I found no evidence it has been tested as a labour-scarcity proxy.

Items marked "(unverified, from background knowledge)" were not confirmed by a source in this session. The report writer should treat them as leads to check, not as facts.

Search budget: about 18 searches and fetches. Several primary pages, such as the full REC trends report, the Indeed GitHub methodology and the Home Office occupation tables, were not opened directly.

---

## 1. Recruiter density and recruiter economics (Companies House, REC, LinkedIn, agency fees, Report on Jobs)

### Takeaway
Two recruiter-side signals are realistic for this project. (a) The **REC/KPMG Report on Jobs staff-availability and pay indices** are frequent and long-running, but they come from a survey of about 400 agencies [STATED], and per-skill detail is paywalled. (b) Agency **fee and margin levels** are the most "revealed" part [REVEALED], but public data on them is only industry-wide or sector-level, not by SOC. Counting recruitment firms by specialism from Companies House is feasible and free, but it is **[SPECULATIVE]**: it is untested as a scarcity proxy and heavily confounded.

### Cited Findings
- The UK Report on Jobs is compiled by S&P Global from questionnaires sent to about 400 UK recruitment and employment consultancies. It reports diffusion indices where 50 means no change, including "staff availability" for permanent and for temp/contract staff, e.g. permanent 61.1 and temp 59.5 in June 2024. The methodology contact is economics@spglobal.com. Full reports with sector and skill detail are by subscription. — [S&P Global PMI press release](https://www.pmi.spglobal.com/Public/Home/PressRelease/5658316cc378476c85fadb7519e6169a); [KPMG press release Mar 2026](https://kpmg.com/uk/en/media/press-releases/2026/03/kpmg-rec-uk-job-report.html)
- The Feb 2026 Report on Jobs said rates of pay growth eased amid further increases in staff availability. — [KPMG press release](https://kpmg.com/uk/en/media/press-releases/2026/03/kpmg-rec-uk-job-report.html)
- The series has run since the late 1990s. Historical commentary refers to "candidate availability falls at fastest rate since 2004", so a long time series exists. — [Recruiter.co.uk 2014](https://www.recruiter.co.uk/news/2014/04/reckpmg-report-jobs-candidate-availability-falls-fastest-rate-2004)
- REC Recruitment Industry Trends (2016/17) put the UK recruitment industry at £32.2bn. 47% of agencies in permanent recruitment made margins (fees) of 15–19%, and a further 12% secured fees of 20–24%. Turnover growth in 2014/15 (+9.7% to £31.5bn) was attributed to better margins in the permanent market. — [REC press release](https://www.rec.uk.com/our-view/news/press-releases/uks-322-billion-recruitment-industry-helped-millions-people-find-work-201617); [HRreview](https://hrreview.co.uk/?p=109413)
- The REC Trends reports are free to REC members. Non-members paid about £500 ex VAT for an earlier edition. — [Recruiter.co.uk](https://www.recruiter.co.uk/news/2012/11/uk-recruitment-industry-grows-43-despite-tough-conditions)
- The REC also runs a "Labour Market Tracker" built on Lightcast job-postings data, so it is ad-based, not recruiter economics. — [REC Jobs Outlook](https://www.rec.uk.com/our-view/research/jobs-outlook/jobs-outlook-may-2023)
- **Companies House Free Company Data Product:**
  - It is a free monthly bulk CSV snapshot of all live companies, with up to four SIC codes per company plus company name and previous names.
  - Dissolved companies are excluded, so historical counts need repeated snapshots or the API.
  - Free separate PSC and accounts products also exist; accounts cover electronically filed accounts only.
  - Sources: [Companies House data products (gov.uk)](https://www.gov.uk/guidance/companies-house-data-products); [CH forum on SIC lists](https://forum.companieshouse.gov.uk/t/how-to-get-company-list-using-sic-code/76/4)
- **LinkedIn Economic Graph:**
  - It publishes a UK hiring rate (indexed to 2016 average, monthly). It ran UK Workforce Reports (2017–2019) and later "Talent Trends" reports.
  - Researcher and government access goes through a data-sharing programme with governance controls. No open self-serve research access was documented.
  - Talent Insights is a paid LinkedIn product.
  - Sources: [Economic Graph](https://economicgraph.linkedin.com/); [LinkedIn engineering blog](https://engineering.linkedin.com/blog/2023/from-the-economic-graph-to-economic-insights--building-the-infra); [UK Workforce Report Jan 2018](https://economicgraph.linkedin.com/resources/linkedin-workforce-report-uk-january-2018)

### Inferences
- **Recruiter firm counts by specialism [SPECULATIVE]:**
  - SIC 78100 covers employment placement agencies, 78200 temporary employment agencies, and 78300 other HR provision. (Code definitions are UK SIC 2007, from background knowledge.)
  - The SIC code does *not* reveal specialism. Specialism would have to be inferred from company names, e.g. regex on "nurs", "medical", "locum", "engineering", "rail", "construction", "IT", "tech", "legal", "driver", "HGV", "care". A better route is the free accounts XBRL/iXBRL product, which could weight firms by turnover or employees where filed.
  - Signal design: net incorporations of specialist agencies per 1,000 employees in the matched SOC group, tracked over time. Use *changes*, not levels, so that persistent visibility and structural differences cancel out.
  - Biases:
    - Small firms often file abbreviated accounts without turnover.
    - Names are noisy, and many generalist agencies cover several specialisms.
    - Low entry costs mean incorporations also track self-employment and IR35 dynamics, not just demand.
- **Correcting for online-visibility bias (the user's software vs oil-refinery worry):**
  - (i) Use Companies House, which is offline and administrative, not LinkedIn. Every agency must register regardless of online presence.
  - (ii) Normalise every intermediary signal by its own long-run occupation mean and use within-occupation changes, i.e. occupation fixed effects. This kills any time-invariant visibility bias.
  - (iii) Validate against ASHE pay growth. A scarcity proxy should co-move with the project's existing real-pay-premium series. Occupations where the two disagree flag either measurement bias or genuinely non-price adjustment.
  - (iv) For LinkedIn-style data, weight by the occupation's LFS employment and by its estimated LinkedIn coverage rate, where coverage = LinkedIn members in occupation ÷ LFS employment.
- **Agency fee percentages:**
  - Fees are revealed willingness to pay. Only industry-level bands are public: 15–19% typical, 20–24% for a minority.
  - Sector or occupation fee bands would require scraping agency terms of business or recruiter salary/fee guides. Hays, Robert Walters and Michael Page publish annual salary guides, but these are compiled from placements and are partly stated (unverified, from background knowledge).
  - Temp-agency **charge rate vs pay rate** spreads would be the cleanest revealed margin. No public SOC-level source was found.
- **Report on Jobs:**
  - It is [STATED], but it surveys intermediaries who observe many placements, and it is monthly and long.
  - The "Demand for staff" sub-indices are by sector, e.g. nursing/medical/care, IT and computing, engineering, construction, hotel and catering (sector list from background knowledge, unverified). The report also lists skills "in short supply" reported by panellists. These map to SOC only at a coarse level.
  - Possible use: a leading or confirmatory indicator for broad occupation groups, not a core measure.

### Gaps
- I could not confirm the current REC Trends report's fee/margin figures (post-2018) or whether margins are broken out by sector.
- I could not access the Report on Jobs methodology document or confirm the exact list of sector and skill categories.
- I found no published study that uses recruitment-agency firm counts as an occupational scarcity indicator.
- LinkedIn eligibility criteria and costs for academic access were not found.

---

## 2. Headhunter/retained search, signing bonuses, golden hellos, international recruitment, retention payments

### Takeaway
The best-documented "price of scarcity" in the UK public sector is **DfE teacher-training bursaries and scholarships by subject**. They are set annually and set higher where recruitment falls short of targets. They are revealed government willingness to pay, but they are policy-set rather than market prices [HYBRID]. **NHS agency and locum spend** is a large revealed cost of shortage in health. It is available only fragmentarily via trust FOIs and NHS England finance publications in this session's search. **Skilled Worker sponsorship** is a strong revealed signal: employers pay substantial fees to hire from abroad. However, I could not confirm an official SOC-level public table.

### Cited Findings
- **Teacher bursaries and scholarships, 2025/26:**
  - Chemistry, computing, maths and physics bursaries are £29,000, and scholarships in those subjects are £31,000.
  - Biology, D&T, geography and languages bursaries are £26,000.
  - Postgraduate teaching apprenticeship grants in shortage subjects equal the bursary; elsewhere they are £9,000 lower.
  - Sources: [DfE funding ITT 2025/26 (gov.uk)](https://www.gov.uk/government/publications/funding-initial-teacher-training-itt/funding-initial-teacher-training-itt-academic-year-2025-to-2026); [NASBTT](https://www.nasbtt.org.uk/dfe-we-have-now-announced-the-financial-incentives-for-itt-courses-starting-in-2025-26/); [St Mary's University](https://stmarys.ac.uk/teacher-training/funding/bursary.aspx)
  - Sources conflict: Prospects lists £28,000 for the top tier. — [Prospects](https://prospects.ac.uk/postgraduate-study/teacher-training/funding-teacher-training)
- NFER: DfE recruited only 62% of its secondary ITT target in 2024/25, projected to rise to about 85% for 2025/26. NFER notes DfE cut bursaries for several subjects, including four that NFER forecast to be below target. — [NFER](https://www.nfer.ac.uk/press-releases/nfer-comments-on-dfe-s-teacher-training-incentives-announcement/)
- DfE reported a 33% increase in physics trainees and 42% in computing trainees, which it linked to incentives. — [gov.uk press release](https://www.gov.uk/government/news/pupils-to-benefit-from-more-specialist-teachers-in-classrooms)
- **NHS agency and locum spend:**
  - Data is available at trust level via FOI. Examples:
    - East London NHS FT: agency and locum nurses £5.61m (21/22), £6.15m (22/23), £4.86m (23/24); doctors £6.49m, £6.76m, £4.50m.
    - Mersey West Lancs: in FY23/24, agency and locum doctors (£7.3m) exceeded nurses (£6.7m).
  - Definitions vary by trust.
  - Sources: [ELFT FOI](https://elft.nhs.uk/sites/default/files/2024-12/anon_response_-_foi_da5745.pdf); [Mersey West Lancs FOI](https://www.merseywestlancs.nhs.uk//resources/download/sthk-6797912c88be90.29984840)
- Scottish Labour (party claim, press) said 2024/25 agency and bank nurse costs were more than double 2018/19 and nearly triple 2014/15. — [The Scotsman](https://www.scotsman.com/news/politics/almost-ps2bn-spent-on-temporary-nurses-and-midwives-over-five-years-5210832)
- **Skilled Worker sponsorship:**
  - ONS does not hold Certificate of Sponsorship records by company and refers requests to the Home Office. — [ONS FOI-2024-2453](https://cy.ons.gov.uk/aboutus/transparencyandgovernance/freedomofinformationfoi/certificatesofsponsorshipcosofferedbyukcompanies)
  - A third-party aggregator using Home Office FOI data reports about 281,580 Skilled Worker CoS in 2023 and 262,480 in 2024. It reports councils sponsoring mainly social workers (SOC 2461), planners (2452), civil engineers (2121) and environmental health officers (2483). It notes that 2021–24 figures count CoS *assigned*, while 2025 counts CoS *used*, which are 6–12% lower. This source is unverified, so treat it with caution. — [huntukvisasponsors.com](https://huntukvisasponsors.com/council-jobs); [top sponsors 2024](https://huntukvisasponsors.com/top-visa-sponsors?year=2024)

### Inferences
- **Teacher bursaries [HYBRID, high quality]:**
  - The series runs annually from about 2010 by subject, though the cash amounts have changed many times. It maps cleanly to SOC 2314 (secondary teachers) split by subject, which ASHE cannot do. So it adds within-occupation granularity.
  - Bias: amounts follow DfE's Teacher Workforce Model targets (a forecast), so they are part policy and part revealed. The *recruitment-vs-target ratio*, i.e. ITT census actuals ÷ target, is more revealed than the bursary itself. (ITT census and targets exist on Explore Education Statistics; unverified, from background knowledge.)
- **Skilled Worker / sponsorship [REVEALED, potentially strong]:**
  - Sponsoring is costly. Employers pay the Immigration Skills Charge per worker per year (historically £1,000 per year for large sponsors), the CoS fee, and compliance costs. (Fee figures are from background knowledge and unverified; the ISC was reported as being raised in 2025.)
  - So the CoS count per 1,000 employees by SOC is a revealed "willing to pay a premium to import" signal.
  - The Home Office quarterly "Immigration system statistics" detailed work-visa tables are believed to include Skilled Worker / Health and Care visa applications by occupation (SOC) (unverified, from background knowledge; check gov.uk "Immigration system statistics data tables", Work tables "Occ_D").
  - Biases:
    - Eligibility rules change often: the RQF6 threshold and salary thresholds in 2024–25, the Immigration Salary List, and care-worker route closure in July 2025 (the care-worker point is unverified).
    - Some changes are policy-driven rather than market-driven.
  - Possible use: occupation-year panel, with a dummy for rule changes.
- **NHS agency spend [REVEALED]:**
  - Paying agency premiums above Agenda for Change rates is the classic revealed scarcity cost in pay-regulated occupations. These are exactly the occupations where ASHE pay growth *cannot* reveal scarcity, because pay is set nationally.
  - National totals are in NHS England/NHSI provider finance returns, and agency price caps are published (unverified). Split by staff group (nursing, medical, AHP, healthcare scientists) is plausible from trust annual accounts.
  - **This is the key complement to ASHE for administered-pay occupations.** The same logic applies to education (supply teacher agency spend; local authority and academy accounts) and social work (agency social worker spend; DfE children's social work workforce statistics report an agency worker rate, unverified).
- **Retained search / headhunting:** I found no public UK data. [SPECULATIVE] A possible proxy is headcount and revenue in listed executive-search firms' UK segments (e.g. Korn Ferry, Odgers Berndtson), but it is not occupation-specific.
- **Signing bonuses in private sector:** these only appear in advert text (see section 7). ASHE has incentive/bonus pay components but not sign-on bonuses specifically (unverified).

### Gaps
- Official SOC-level CoS/visa-by-occupation table not confirmed.
- No national NHS agency spend by staff group retrieved.
- GP/nurse "golden hello" schemes (e.g. NHS Targeted Enhanced Recruitment Scheme for GP trainees in hard-to-recruit areas) not researched in this session.
- No UK data found on private-sector sign-on bonus prevalence by occupation.

---

## 3. Attention / search data (Google Trends: consumer demand vs "how to become" supply intent)

### Takeaway
Google Trends is free and well-established in UK labour nowcasting (unemployment). Its new **API (alpha, July 2025)** fixes the old rescaling problem, but access is allowlisted. Occupation-level use, such as "plumber near me" as a demand signal and "how to become an electrician" as a supply-intent signal, is **[SPECULATIVE]**. I found no UK paper validating it. Search is attention, not payment, so it is better described as [HYBRID]: a revealed action, but costless.

### Cited Findings
- Smith (2016), "Google's MIDAS Touch: Predicting UK Unemployment with Internet Search Data", *Journal of Forecasting* 35:263–284. It finds that Google search variables improve UK unemployment forecasts, but warns that reliance on single terms tied to benefit names is risky. — [vLex abstract](https://law-journals-books.vlex.com/vid/google-s-midas-touch-855684562)
- Bank of England work by McLaren and Shanbhogue argued job-search and benefit queries are useful for monitoring the UK labour market. — [netimperative coverage](https://netimperative.com/?p=1819)
- Ross (2013, Strathclyde/Fraser of Allander) proposes a keyword-selection method for nowcasting with Google Trends. — [Strathprints](https://strathprints.strath.ac.uk/46731/)
- Pavlicek and Kristoufek (2015) found mixed results across Visegrad countries for unemployment nowcasting. — [Warwick WRAP / RePEc](https://ideas.repec.org/a/gam/jsusta/v12y2020i3p1011-d314780.html)
- **Google Trends API (alpha):**
  - It was announced 24 July 2025. It provides **consistently scaled** data that can be merged across requests, unlike the website's per-request 0–100 rescaling.
  - It covers a rolling 5-year window, with daily, weekly, monthly or yearly aggregation and ISO 3166-2 regional granularity.
  - It is still allowlisted via an application form, with no public pricing or quotas.
  - Sources: [Google developers blog](https://developers.google.com/search/blog/2025/07/trends-api); [alpha signup page](https://developers.google.com/search/apis/trends); [Search Engine Journal](https://www.searchenginejournal.com/google-trends-api-alpha-mueller-confirms-small-pilot-group/554078/)

### Inferences
- **Proposed design [SPECULATIVE]:**
  - For each trade occupation, build two indices:
    - D = consumer demand queries ("plumber near me", "emergency electrician", "boiler engineer cost", "[trade] prices").
    - S = supply-intent queries ("how to become a [trade]", "[trade] course", "[trade] apprenticeship", "[trade] salary").
  - Signals: D/S ratio, and "cost"/"price" queries as a share of all trade queries. A rising share of price-checking queries may indicate rising prices.
  - It works only for occupations with a consumer-facing or career-curious search footprint: trades, care, teaching, nursing, HGV driving. It does **not** work for oil refinery operatives or industrial roles, which is exactly the user's visibility concern, inverted.
- **Biases:**
  - Search-volume shifts from Google product changes, such as Local Services Ads and "near me" UX.
  - Media shocks, e.g. a "HGV driver shortage" news cycle in 2021 inflates "how to become an HGV driver".
  - Sampling noise at low volume. The website returns 0 for low-volume terms.
  - Supply-intent searches are cheap talk compared with enrolments (section 5).
- **Better use:** a *high-frequency leading indicator* to cross-check against UCAS, apprenticeship and FE enrolment data, which are annual and revealed. Use free website data via the `pytrends`-style unofficial scrapers (fragile; terms of service risk) until API access is granted.

### Gaps
- I found no UK study validating occupation-specific Google Trends terms against wages or vacancies.
- I did not find a confirmed URL for the Bank of England McLaren and Shanbhogue paper itself (2011 Quarterly Bulletin, from background knowledge, unverified).

---

## 4. Platform marketplaces (Checkatrade, MyBuilder, Upwork/Fiverr, Online Labour Index, ITJobsWatch)

### Takeaway
The best platform signal for the "bids per job" idea would be MyBuilder/Checkatrade's internal data (quotes per lead, lead price, response time). It is **not public**. Their published reports are commissioned forecasts (e.g. Capital Economics for Checkatrade), which are [STATED/forecast]. The Oxford **Online Labour Index** is open (Figshare, CC-BY) by occupation and employer country, including the UK as buyer, but collection **stopped in summer 2024**. **ITJobsWatch** is an underrated free UK source: daily-updated median **contractor day rates** and permanent salaries by skill since 2004, CC licensed. Contract rates are a revealed spot price for scarce IT and engineering skills.

### Cited Findings
- **Online Labour Index (OLI):**
  - It tracks projects/tasks posted on major English-, Spanish- and Russian-language online freelance platforms, 12 platforms in OLI 2020.
  - Data is classified by occupation and by employer country, and indexed to the May 2016 daily average = 100.
  - It is open data on Figshare (CC-BY), with a download button on the iLabour/OLO visualisation.
  - Sources: [OLI 2020 paper, arXiv](https://arxiv.org/pdf/2105.09148); [gigeconomydata.org](https://www.gigeconomydata.org/research/data-sources/online-labour-index); [OII](https://www.oii.ox.ac.uk/rise-of-online-work-captured-in-the-first-online-labour-index/)
  - The Online Labour Observatory "ceased all data collection activities" as of summer 2024. Archived data remains. — [Online Labour Observatory](https://onlinelabourobservatory.org/oli-demand/)
  - Citation: Stephany, Kässi, Rani and Lehdonvirta (2021), *Big Data & Society*, doi:10.1177/20539517211043240.
- **Checkatrade:**
  - The UK Trade Skills Index was produced by Capital Economics for Checkatrade. The 2023 edition estimated 937,000 new trades recruits needed in a decade, about a quarter-million of them apprentices.
  - The later edition projects 40% sector growth over 10 years. These are forecasts.
  - Sources: [Capital Economics](https://www.capitaleconomics.com/newsroom/alarming-shortage-skilled-labourers); [Edge Foundation summary 2024](https://edge.co.uk/research/skills-shortages/skills-shortages-publication-library/uk-trade-skills-index-report-2024); [Checkatrade Trade Nation report 2025](https://www.checkatrade.com/blog/news/trade-nation-report/)
- **MyBuilder:** its 2025 skills-shortage blog cites "close to a million" tradespeople needed by 2032 (forecast). — [MyBuilder blog](https://www.mybuilder.com/blog/skills-shortage-2025)
- **ITJobsWatch:**
  - Data runs since 2004 and is recalculated daily under a Creative Commons licence.
  - Contract rates come directly from quoted figures; hourly and daily are not converted into each other.
  - Per-skill pages give median daily rates over rolling 3- or 6-month windows, with year-ago comparisons.
  - Sources: [ITJobsWatch about](https://itjobswatch.co.uk/about); [example skill page](https://itjobswatch.co.uk/contracts/london/rust%20engineer.do)
- Historical recruiter reports show IT contract rates outpacing permanent pay, e.g. 2015: contract +3.9% vs perm +3.0%; Q2 2016: average day rate £431, +9.1% y/y. — [umbrella.co.uk](https://www.umbrella.co.uk/node/718); [ManpowerGroup Experis infographic](https://www.manpowergroup.co.uk/wp-content/uploads/2016/09/EXP_website-techcities-Q216_infographic.pdf)

### Inferences
- **ITJobsWatch contractor day rates [HYBRID→REVEALED]:**
  - Rates are advertised, not transacted, but contract markets clear fast and agencies quote near-market rates.
  - The contract-to-permanent premium per skill is a scarcity measure. Contractors are hired when the need is urgent, so a rising contract/perm ratio means urgent unmet demand. This is **[SPECULATIVE]** as a validated measure.
  - Coverage is IT-heavy. ITJobsWatch's sister sites may cover other sectors (unverified).
  - Bias: IR35 reforms (public sector 2017, private sector April 2021) shift contract rates for tax reasons. Control for these with dummies.
- **OLI:** useful only for remotely deliverable occupations (software, creative, writing, clerical). The UK appears as an *employer* country, so it shows UK demand for remote freelance labour by occupation, 2016–mid-2024. It is not a scarcity measure for physical occupations. A possible use is to see whether UK employers substitute toward offshore freelancers in occupations where ASHE shows a real pay premium [SPECULATIVE].
- **Trade marketplaces:**
  - The ideal revealed metrics are quotes per job, % of jobs receiving zero responses, time-to-first-response, and price per lead charged to tradespeople. On MyBuilder, tradespeople pay to express interest/shortlist (business model from background knowledge, unverified), so lead price is literally a market price for customer access. It should fall when trades are scarce, because customers are plentiful relative to trades.
  - None of these metrics are published. Getting them would require a data partnership, or scraping public job listings and response counts, where visible, with terms-of-service and ethics caveats.
  - All of this is [SPECULATIVE].
- **Upwork/Fiverr rates:** freelancer-set asking rates are [STATED-ish], and the platforms are global, not UK-specific. Low value for this project.

### Gaps
- I did not verify the exact Figshare DOI/URL of the OLI dataset.
- I did not find whether MyBuilder or Checkatrade have ever released lead-response statistics.
- I did not check Upwork's research arm for UK occupation data.

---

## 5. Education-market signals (UCAS, apprenticeships, private training)

### Takeaway
Education choices are revealed supply-pipeline behaviour. People commit fees and years. **UCAS end-of-cycle data** (free CSVs, applications and acceptances by subject group) is the best source. Apprenticeship applications per vacancy data is **not routinely published**. The last official release I found is a 2021 PDF. Private fast-track course fees are **[SPECULATIVE]**, with no dataset found.

### Cited Findings
- **UCAS end-of-cycle data resources:**
  - Published annually (2016–2025 pages found) with sector-level and provider-level CSVs. The 2023 sector-level CSV bundle is about 113 MB, too large for Excel.
  - The subject classification uses HECoS-based subject groups. In 2022 some applicant fields were removed due to a filtering bug.
  - UCAS says it is considering releasing a time series.
  - Sources: [UCAS EoC 2025](https://www.ucas.com/node/470691); [UCAS EoC 2023](https://www.ucas.com/data-and-analysis/undergraduate-statistics-and-reports/ucas-undergraduate-end-cycle-data-resources-2023); [UCAS EoC 2022](https://ucas.com/data-and-analysis/undergraduate-statistics-and-reports/ucas-undergraduate-end-cycle-data-resources-2022)
- **Apprenticeship demand/supply:**
  - DfE/ESFA published a one-off "Apprenticeship vacancies: demand and supply data" PDF (5 pages, 21 July 2021) for the House of Lords Youth Unemployment Committee. It covers under-25s applying via Find an Apprenticeship (FAA) vs those gaining places, England only.
  - No later update or occupation breakdown is shown.
  - A July 2021 DfE notice states FAA vacancy and application data "is not currently published".
  - FAA covers only a proportion of apprenticeship vacancies, and offline applications are excluded.
  - Sources: [gov.uk transparency data](https://gov.uk/government/publications/apprenticeship-vacancies-demand-and-supply-data); [DfE ad-hoc notice 2021](https://dera.ioe.ac.uk/38283/1/HoL_ad-hoc_Template_July_2021.pdf)
  - The older FE Data Library "Apprenticeship vacancies" archive was last updated April 2017. — [gov.uk archive](https://www.gov.uk/government/statistical-data-sets/fe-data-library-apprenticeship-vacancies-archive); [data.gov.uk](https://www.data.gov.uk/dataset/apprenticeship-vacancies)
- Historical NAS figures show roughly 10–17 online applications per apprenticeship vacancy. The highest ratios were in arts/media and ICT (about 17 per vacancy). — [FE News](https://fenews.co.uk/?p=10898)
  - Caution: a search snippet dated this "26 April 2026", but the content (1.4m applications, 32,600 vacancies) matches the early 2010s. The date is likely wrong.
- Apprenticeship starts fell from 522,000 (2011) to 354,000 (2025), per Checkatrade citing DfE figures. Only 12% of trade businesses took an apprentice in the last year (Checkatrade survey). — [Checkatrade NEETs piece](https://www.checkatrade.com/blog/news/NEETS-crisis/)

### Inferences
- **UCAS [REVEALED supply pipeline]:**
  - Map HECoS/CAH subject → graduate occupation, using the HESA Graduate Outcomes subject→SOC matrix (unverified mapping source).
  - Signals: (a) applicants per place (applications ÷ acceptances) as a supply-intent intensity; (b) acceptance growth as future supply.
  - Low applicants per place plus rising real pay (ASHE) means strong scarcity. Example: nursing applications fell after the 2017 bursary removal. That is a known policy event useful as a natural experiment (from background knowledge, unverified).
  - Bias: university places are capacity-constrained or regulated (medicine caps). Acceptances reflect supply of *places* as much as demand for careers.
- **Apprenticeships:**
  - Use DfE "Apprenticeships" statistics on Explore Education Statistics (starts by standard/framework, which map to SOC via IfATE occupational standards; unverified). Starts are a revealed joint outcome of employer and learner.
  - Applications per vacancy would need an FOI to DfE for FAA data by route or standard. That would be a high-value FOI target.
- **Private training fees [SPECULATIVE]:**
  - Track advertised prices of fast-track courses (e.g. domestic electrician, gas Safe ACS, HGV Class C/CE licence) over time using the Wayback Machine (archive.org) snapshots of major providers' price pages.
  - Rising fees with rising enrolment means career-switch demand into a scarce trade. Willingness to pay about £5–10k out of pocket is strongly revealed. (The fee level is illustrative, not sourced.)
  - The DVSA publishes HGV driving test counts and pass rates monthly. These are a revealed supply-pipeline proxy for SOC 8211, and the 2021 shortage response is visible (from background knowledge, unverified).

### Gaps
- No current official FAA applications-per-vacancy series.
- The UCAS subject→SOC mapping was not researched.
- No dataset found on private training course fees.
- DVSA HGV test statistics not verified in this session.

---

## 6. Other creative revealed signals (job-to-job moves, used tools/vans, relocation, employer-funded training, pay-transparency sites)

### Takeaway
Several unusual proxies are plausible but **untested [SPECULATIVE]**. The one with established theory and UK data is **job-to-job (poaching) flows by occupation** from LFS longitudinal data [REVEALED], noting LFS sample-quality problems since 2023. Self-reported salary sites (Glassdoor) are [STATED]. Indeed's wage tracker uses *posted* wages, which is [HYBRID]: an employer commitment, but not a transaction.

### Cited Findings
- **Indeed Wage Tracker:**
  - It computes the median posted wage per country × month × job title × region × salary type, then tracks growth within narrowly defined jobs to control for composition. It is loosely modelled on the Atlanta Fed tracker but follows postings, not workers.
  - The 2022 launch used 24 million postings from Jan 2018 to Oct 2022 for the UK and six euro-area countries.
  - Methodology is on Hiring Lab's GitHub. Data is on data.indeed.com. Postings indices are also on FRED (e.g. IHLIDXGB); some category series are discontinued.
  - Sources: [Hiring Lab UK wage growth](https://www.hiringlab.org/uk/blog/2022/11/09/wage-growth-in-europe/); [Hiring Lab data FAQ](https://www.hiringlab.org/indeed-data-faq-2/); [FRED IHLIDXGB](https://fred.stlouisfed.org/data/IHLIDXGB); [FRED discontinued category](https://fred.stlouisfed.org/series/IHLCHGGBTPHUMARESO)

### Inferences
- **Job-to-job flows [REVEALED]:**
  - A rising share of employees moving employer directly (without unemployment) within an occupation means employers are poaching, i.e. paying to lure.
  - Sources:
    - The LFS two-quarter/five-quarter longitudinal datasets, via the UK Data Service, free with registration. SOC is available.
    - ASHE panel microdata, via the ONS Secure Research Service (SRS), restricted. It can identify employer changes and the "switcher pay premium" by occupation.
  - The **switcher premium** (pay growth of job-changers minus stayers, by SOC) is perhaps the single best revealed scarcity measure compatible with the project's existing ASHE pipeline, though it needs SRS access. (Method idea from background knowledge of the Atlanta Fed tracker; UK SOC-level implementation not found.)
- **Second-hand tool prices / van finance [SPECULATIVE]:**
  - The idea is that eBay sold-listing prices for trade-specific kit, such as Megger testers or Hilti tools, rise when new entrants flood a trade, so they act as a *supply* inflow signal.
  - Biases: confounded by general inflation and tool supply chains. No dataset or study found. Low priority.
- **Relocation packages / employer-funded training [SPECULATIVE]:**
  - Only observable in advert text (see section 7), or in the DfE **Employer Skills Survey** (training spend, hard-to-fill vacancies; a survey, so [STATED]).
  - The apprenticeship levy transfer and use data may be a revealed signal of employer training investment by sector (unverified).
- **LinkedIn "open to work" ratios:** not publicly available. They would require LinkedIn partnership. Heavily biased toward white-collar occupations [SPECULATIVE].
- **Glassdoor/Indeed salary reviews [STATED]:**
  - Self-reported, selection-biased toward dissatisfied or online-active workers.
  - Inferior to ASHE, which the project already has. Not recommended.
- **Indeed wage tracker [HYBRID]:**
  - The within-job-title median controls for composition. It is monthly and more timely than ASHE (annual, April reference).
  - The UK occupational breakdown on data.indeed.com is by Indeed's occupational categories, not SOC (unverified).
  - Possible use: a nowcast of the ASHE real-pay premium between April releases.
- **Exam/licence/registration counts [REVEALED supply]:**
  - Regulators' registers are counts of people who paid to be licensed. Examples: NMC register (nurses, including international joiners), HCPC, Gas Safe Register, GMC, SIA licences, DVSA HGV tests.
  - Inflow by source (domestic vs international) is especially informative: the NMC publishes six-monthly register reports with country of training (from background knowledge, unverified).
  - These cover regulated occupations well, complementing ASHE where pay is administered.

### Gaps
- No UK SOC-level switcher-premium study found in this session.
- data.indeed.com UK occupation granularity not verified.
- No data source found for used-tool prices or trade van finance by occupation.

---

## 7. Assessment of job-ad-derived signals (Adzuna, Textkernel/Lightcast, ONS online job adverts, Reed): is there a robust revealed use?

### Takeaway
Yes, with care. Vacancy *counts* are weak and stated-ish. Adverts are cheap, duplicated, ghost-posted, and skewed to online-recruiting occupations. But **advertised pay** (employer commits publicly to a price), **within-job-title advertised-pay growth** (Indeed method), **advert duration / re-posting**, and **share of ads offering incentives** are defensible [HYBRID→REVEALED] signals. The literature links vacancy duration to tightness, with mixed evidence. Public access: the **Adzuna API is free** (salary history by category, roughly 12–24 months). **ONS/Textkernel** gives free advert counts by SOC 2020 × local authority, monthly 2017–2025. **Lightcast** is paid.

### Cited Findings
- **ONS online job adverts (Textkernel):**
  - "Official statistics in development". Textkernel scrapes about 90,000 job boards and recruitment pages.
  - The ONS release gives online job advert counts by SOC 2020 × local authority, monthly, January 2017–July 2025 (released 29 Aug 2025).
  - Textkernel derives salary in-house, but no salary tables were confirmed in the ONS release.
  - Sources: [ONS Textkernel user guide](https://www.ons.gov.uk/employmentandlabourmarket/peopleinwork/employmentandemployeetypes/methodologies/measuringlabourdemandvolumesacrosstheukusingtextkerneldatauserguide); [ONS release Jan 2017–Jul 2025](https://www.ons.gov.uk/releases/labourdemandvolumesbystandardoccupationclassificationsoc2020ukjanuary2017tojuly2025); [ONS dataset](https://www.ons.gov.uk/employmentandlabourmarket/peopleinwork/employmentandemployeetypes/datasets/labourdemandvolumesbyprofessionandlocalauthorityukjanuary2017todecember2022)
- ONS has separately used Adzuna data (job descriptions, titles, locations, categories, salary) in experimental series. — [ONS Textkernel dataset page](https://www.ons.gov.uk/economy/economicoutputandproductivity/output/datasets/textkernelnewonlinejobadverts)
- **Adzuna API:**
  - Free with app_id/app_key registration.
  - The `jobs/gb/history` endpoint returns average advertised salary by month for a category (e.g. `it-jobs`, `engineering-jobs`) and location. The window is about 12 months by default and about 24 at most, per third-party docs (unverified). A minimum of 20+ jobs is needed.
  - There are also histogram, top-companies and geodata endpoints.
  - Sources: [Adzuna historical docs](https://developer.adzuna.com/docs/historical); [Adzuna overview](https://developer.adzuna.com/overview); [adzuna-sdk README](https://cdn.jsdelivr.net/npm/adzuna-sdk@0.1.2/README.md)
- Adzuna's analysis of over 80 million UK ads found average advert duration of 37 days in the latest year, vs 44 the year before. Time-to-hire fell to a seven-year low. — [City AM](https://www.cityam.com/amount-of-time-it-takes-to-hire-workers-drops-to-seven-year-low-of-just-over-a-month/)
- **Turrell et al.:**
  - They built UK vacancy statistics by occupation and region from 15 million Reed.co.uk adverts, with an open-source SOC coder (`occupationcoder`).
  - They noted the UK has had no official vacancy-by-occupation statistics since JobCentre Plus data were discontinued.
  - They flagged online-ad representativeness biases and argued for using such data as a complement to surveys.
  - Sources: [NBER w25837](https://nber.org/papers/w25837); [NBER chapter](https://www.nber.org/chapters/c14277); [Bank Underground](https://bankunderground.co.uk/2018/09/05/making-big-data-work-for-economics/)
- **Vacancy duration literature:**
  - A Nottingham discussion paper finds vacancy duration varies procyclically with tightness and by occupation, education requirements and firm size. — [Nottingham DP 01-07](https://nottingham.ac.uk/economics/documents/discussion-papers/01-07.pdf)
  - Ziegler (2025, IZA conference, Austrian matched applicant data) measures tightness as suitable applicants per vacancy. — [Ziegler](https://conference.iza.org/DATA_2025/ziegler_l22331.pdf)
  - Ma and Samaniego de la Parra study tightness and recruitment behaviour on a job board with 5m+ postings. — [IZA 2021](https://conference.iza.org/conference_files/DATA_2021/samaniego%20de%20la%20parra_b31480.pdf)
  - Contrary evidence: a Dice.com study of 125m applications finds tightness has "tiny effects on posting durations". — [BFI Application Flows](https://bfi.uchicago.edu/working-paper/application-flows/)
- Indeed's posted-wage tracker method controls for job-mix composition. — [Hiring Lab](https://www.hiringlab.org/uk/blog/2022/11/09/wage-growth-in-europe/)

### Inferences
- **Robust revealed uses of ad data, ranked:**
  1. **Advertised pay growth within job title, deflated by CPIH, by SOC** [HYBRID].
     - Why it is defensible: a posted wage is a public commitment the employer must honour to fill, so it is closer to revealed than a vacancy count. Mapping titles→SOC 4-digit via `occupationcoder` or ONS SOC coding tools gives a direct monthly comparator to the project's ASHE measure.
     - Bias: only about half of UK ads post salary (estimate from background knowledge, unverified). Posting propensity differs by occupation, with professionals posting less. Use the Indeed or Textkernel extract, or the Adzuna API at category level.
  2. **Advertised-minus-ASHE pay gap by SOC** [SPECULATIVE].
     - If employers advertise well above the ASHE median for the same SOC, they are bidding above incumbents' pay. That is a "new-hire premium", a scarcity signal.
  3. **Vacancy duration / re-posting rate** [REVEALED, mixed evidence].
     - Repeated re-posting of the same role, or long duration, means failure to fill at the offered price.
     - It needs ad-level microdata (Textkernel or Lightcast, paid), or a self-built Adzuna API panel tracking ad IDs over time (free but forward-looking only).
     - Biases: "evergreen" ads by agencies, and ads removed when the board's paid period ends. The Dice evidence suggests weak links.
  4. **Incentive-language share** [SPECULATIVE].
     - Share of ads per SOC mentioning "signing bonus", "golden hello", "relocation", "visa sponsorship", "training provided / no experience needed", or "4-day week".
     - Lowering requirements ("no experience needed") is a revealed non-wage adjustment to scarcity, and is important where pay is sticky or administered.
     - Needs ad text, available from the Adzuna API description snippets (truncated) or Textkernel/Lightcast.
  5. **Agency share of ads by SOC** [SPECULATIVE].
     - Share of ads posted by recruitment agencies vs direct employers. Employers paying 15–25% fees reveal difficulty.
     - This links the user's "recruiter density" idea to a measurable, occupation-specific quantity.
     - It **partly corrects the visibility bias**: it is a *within-online-channel ratio*, so occupations that are under-represented online overall do not mechanically score low.
     - Adzuna/Indeed results often flag the company as an agency. Textkernel has an advertiser-type field (from background knowledge, unverified).
- **Why counts are weak:**
  - Duplicated ads.
  - Changes in board coverage, e.g. Textkernel's 90k sources change over time.
  - Representation bias toward professional and online-recruited occupations. Turrell et al. note this. ONS also labels the series "in development".
  - Raw counts confound demand with recruitment-channel shifts.
  - If used at all, use the vacancies ÷ (LFS unemployed-last-in-SOC or claimant count by sought occupation) ratio, in changes, with occupation fixed effects.
- **Plug-in to the project:**
  - Build an occupation × year panel (4-digit SOC 2020, crosswalked to SOC 2010 where needed for the 2011–2020 ASHE series) with:
    - (a) the ASHE real-pay premium (existing);
    - (b) the advertised-pay premium (Indeed/Textkernel/Adzuna);
    - (c) intermediary intensity: agency share of ads, Report on Jobs sector index, Companies House specialist agency net incorporations;
    - (d) costly-import signals: Skilled Worker visas per 1,000 employees;
    - (e) administered-pay workaround costs: NHS/education agency spend, bursaries;
    - (f) pipeline: UCAS applicants per place, apprenticeship starts, regulator register inflows.
  - Treat (a) as the anchor. Use the others to (i) confirm, (ii) catch scarcity in administered-pay occupations where (a) is muted, and (iii) give earlier, higher-frequency readings.

### Gaps
- Not confirmed whether ONS/Textkernel publishes advertised salary by SOC.
- Adzuna history-endpoint maximum window not confirmed from official docs.
- No UK study found that validates advertised-pay premiums or agency-share-of-ads against ASHE by SOC.
- Lightcast UK pricing and access for academics not researched.
