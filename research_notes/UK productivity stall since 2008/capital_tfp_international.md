# UK productivity stall since 2008: growth accounting (capital deepening vs labour quality vs TFP), investment, and international comparison

Method note: in addition to the literature, I downloaded and computed directly from two free datasets (my calculations, reproducible):
- **ONS "Growth accounting, multi-factor productivity estimates, UK" annual dataset, Oct-Dec 2024 edition (released 23 May 2025, market sector, 1970-2024)**, file `mfpannual2024q4.xlsx` — [ONS dataset page](https://www.ons.gov.uk/economy/economicoutputandproductivity/productivitymeasures/datasets/growthaccountingannualuk). Tables used: T2 hours, T5 capital services (VICS), T8 capital deepening (capital services per hour), T9 GVA per hour, T15/T17/T18 contributions of labour composition, capital deepening and MFP (in fractions; multiplied by 100 → pp). Contributions sum exactly to GVA-per-hour growth.
- **Penn World Table 11.0 (whole economy, 1950-2023)**, `pwt110.dta` — [PWT / GGDC](https://www.rug.nl/ggdc/productivity/pwt/) (download via [dataverse.nl datafile 554030](https://dataverse.nl/api/access/datafile/554030)). Variables: rgdpna, emp, avh, rnna, hc, rtfpna, cgdpo, labsh.
- **World Bank WDI** gross fixed capital formation % GDP (NE.GDI.FTOT.ZS) via API `https://api.worldbank.org/v2/country/GBR;USA;.../indicator/NE.GDI.FTOT.ZS?format=json` — [World Bank indicator](https://data.worldbank.org/indicator/NE.GDI.FTOT.ZS).
- The OECD SDMX productivity API (`OECD.SDD.TPS, DSD_PDB@DF_PDB_GR` and `DF_PDB_LV`; 9 dimensions REF_AREA.FREQ.MEASURE.ACTIVITY.UNIT_MEASURE.PRICE_BASE.TRANSFORMATION.ASSET_CODE.CONVERSION_TYPE) returned HTTP 500 for every query on 2026-11-02, so OECD figures were not pulled.

All period averages below are average annual log growth (%/yr) unless stated.

## 1. ONS growth accounting: contributions of capital deepening, labour composition and MFP, pre- vs post-2008; has capital per hour stopped growing?

### Takeaway
On ONS's own market-sector growth accounts, about 80% of the slowdown is MFP (TFP). Capital deepening explains about 20-30%. Labour composition offsets a little, because it has *risen* since 2008. Output per hour slowed from 2.62%/yr (1997-2007) to 0.40%/yr (2007-24), a fall of 2.22pp: MFP accounts for -1.82pp, capital deepening -0.47pp and labour composition +0.08pp. Capital services per hour were flat from 2007 to 2019 (index 95.0 in both years, 2022=100), so capital deepening did stop for 12 years. It has since recovered only partly, mostly because hours fell in the pandemic.

### Cited Findings
- **My calculation from ONS MFP annual dataset (market sector)** — [ONS growth accounting annual](https://www.ons.gov.uk/economy/economicoutputandproductivity/productivitymeasures/datasets/growthaccountingannualuk):

| Period | GVA/hour | Capital deepening contrib. (pp) | Labour composition contrib. (pp) | MFP contrib. (pp) | Capital services per hour growth | Capital services (VICS) growth | Hours growth |
|---|---|---|---|---|---|---|---|
| 1970-1990 | 2.11 | 0.75 | 0.06 | 1.30 | 2.37 | 2.64 | 0.27 |
| 1990-2007 | 2.44 | 0.84 | 0.27 | 1.33 | 2.17 | 2.36 | 0.18 |
| 1970-2007 | 2.26 | 0.79 | 0.16 | 1.31 | 2.28 | 2.51 | 0.23 |
| 1997-2007 | 2.62 | 0.57 | 0.30 | 1.75 | 1.53 | 2.05 | 0.52 |
| 2007-2019 | 0.25 | -0.01 | 0.29 | -0.04 | -0.00 | 1.10 | 1.10 |
| 2007-2024 | 0.40 | 0.10 | 0.38 | -0.07 | 0.28 | 1.03 | 0.75 |
| 2019-2024 | 0.79 | 0.36 | 0.57 | -0.14 | 0.98 | 0.87 | -0.11 |

  - Slowdown vs 1970-2007 (−1.86pp): capital deepening −0.69pp (37%), labour composition +0.22pp (−12%), MFP −1.38pp (74%).
  - Slowdown vs 1997-2007 (−2.22pp): capital deepening −0.47pp (21%), labour composition +0.08pp, MFP −1.82pp (82%).
  - Capital services per hour index (2022=100): 2007 95.0, 2010 98.8, 2015 92.4, 2019 95.0, 2022 100.0, 2024 99.8. Capital *shallowed* between 2010 and 2015.
- ONS bulletin (23 May 2025): MFP trend growth was about 1.8%/yr in the decade before 2008, against about −0.01%/yr in 2009-2024. MFP fell 0.6% in 2024 and 1.7% in 2023. ONS calls MFP "the largest contributor to the productivity puzzle" and reports "capital shallowing" in the market sector since 2010. Capital services grew 1.6%/yr over 1998-2007 against 0.3%/yr over 2008-2024 (−0.2% excluding 2009 and 2020). Note: my calculation gives VICS growth of about 1%/yr for 2007-24, and the bulletin's 0.3% looks closer to capital *per hour*, so the bulletin wording may refer to a different concept. Check against the tables. — [ONS bulletin](https://www.ons.gov.uk/economy/economicoutputandproductivity/productivitymeasures/bulletins/growthaccountingmultifactorproductivityestimatesuk/latest)
- ONS bulletin: in 2024 labour composition contributed 0.4pp, against a 2008-2024 average of 0.38pp. Degree-holders' share of market-sector hours rose from 12% (1994) to 21% (2008) and 39% (2024). Business investment grew 2.0% in 2024, but capital services grew only 0.9% and capital deepening was −0.9% because hours rose 1.8%. — [ONS bulletin](https://www.ons.gov.uk/economy/economicoutputandproductivity/productivitymeasures/bulletins/growthaccountingmultifactorproductivityestimatesuk/latest)
- Goodridge, Haskel & Wallis (Economica): the UK puzzle "is a TFP puzzle", not explained by labour or capital services. R&D capitalisation does not explain it. About 35% of the TFP gap is attributable to oil and gas and finance. — [Imperial Spiral record](https://spiral.imperial.ac.uk/entities/publication/1ae1cad1-4908-4330-9565-90cd26b7cca6)
- Goodridge & Haskel (Productivity Institute WP 022, 27 June 2022), covering the non-farm market sector 2000-2019 across 40 industries with the full range of intangibles capitalised:
  - The 2019 labour productivity level is 27 log points (≈31%) below its 2000-07 trend.
  - Of the slowdown, 35% comes from capital deepening (25% tangible, 10% intangible), 78% from TFP, about 5% from capitalising intangibles, and 0% from between-industry reallocation. The shares do not sum to 100%; the paper's other components are not stated on the summary page.
  - The slowdown is largest in intangible-, knowledge- and digital-intensive industries.
  - The authors frame it as an "innovation" slowdown: intangible capital deepening plus TFP.

  — [Productivity Institute](https://productivity.ac.uk/research/accounting-for-the-slowdown-in-uk-innovation-and-productivity)

### Inferences
- The ONS data and the academic studies converge on the same split: TFP is roughly 75-80% of the slowdown and capital deepening roughly 20-35%. The capital share is larger with intangibles included or a 1970-2007 baseline, smaller with a 1997-2007 baseline. Labour quality is not a cause; it has kept improving, and the graduate share of hours has nearly doubled since 2008.
- In ONS market-sector data, 2007-2019 labour productivity growth (0.25%/yr) is almost exactly the labour-composition contribution (0.29pp). Effectively all of the 2007-19 gain came from a more educated workforce, with zero net contribution from capital per hour and from MFP.
- **Testable:** the user's project can reproduce this table from `mfpannual2024q4.xlsx`, and can split capital deepening by asset using the VICS dataset.

### Gaps
- ONS ICT vs non-ICT split of capital deepening was not extracted. It is in the VICS dataset by asset (see section 5 links).
- No direct test was found of how much measured MFP reflects mismeasurement or capacity utilisation. ONS adds utilisation factors only for Covid.
- The Nov 2025 ONS MFP release (covering 2025) was not checked; the figures above end in 2024.

## 2. UK investment levels vs G7; why decent investment volume growth coexists with low capital deepening

### Takeaway
The UK's total investment rate (GFCF/GDP) has been the lowest or near-lowest in the G7 for most years since the 1990s: about 17.6% of GDP in 2008-19, against about 20-26% for peers. Since 2008, business investment volume growth of about 2%/yr has produced capital services growth of only about 1%/yr. Hours grew about 0.75-1.1%/yr, so capital per hour barely moved. Two further factors are likely contributors: a low starting level after the 2008-09 collapse, and a high-depreciation asset mix.

### Cited Findings
- **My calculation from World Bank WDI GFCF % GDP (total economy)**, period averages — [World Bank NE.GDI.FTOT.ZS](https://data.worldbank.org/indicator/NE.GDI.FTOT.ZS):

| Period | UK | US | Germany | France | Italy | Japan | Canada | Netherlands |
|---|---|---|---|---|---|---|---|---|
| 1970-89 | 23.7 | 22.5 | 24.8 | 24.2 | 24.7 | 35.3 | 22.7 | 22.8 |
| 1990-2007 | 18.8 | 21.7 | 22.1 | 20.9 | 21.0 | 30.6 | 20.3 | 21.6 |
| 2008-19 | 17.6 | 20.1 | 19.9 | 21.6 | 18.6 | 25.7 | 23.4 | 19.9 |
| 2020-24 | 18.7 | 21.4 | 21.2 | 22.9 | 21.0 | 27.5 | 23.2 | 20.5 |

  - The UK had the lowest GFCF/GDP in the G7 in 27 of the 55 years 1970-2024: 1980-83, 1994-2013 (except 1996), and 2021-24. In 2014-2020 another G7 country (likely Italy) was lower.
- IPPR (2024): for 2022, UK business investment (GFCF by corporations, OECD data) was the lowest in the G7 for the third year running and 28th of 31 OECD countries. The UK was bottom of the G7 for total investment in 24 of the last 30 years and was last at the G7 average in 1990. IPPR puts the investment forgone relative to an average G7 position at about £1.9 trillion in real terms (advocacy estimate). — [IPPR](https://ippr.org/media-office/revealed-investment-in-uk-is-lowest-in-g7-for-third-year-in-a-row-new-data-shows)
- IPPR (2026, per search snippet; full page not read): UK private-company investment was 11.1% of GDP in 2023, second-lowest in the G7 above Canada. Japan was 18.2%, France 12.7% and Germany 12%. — [IPPR media office](https://www.ippr.org/media-office/uk-business-investment-fell-to-lowest-rate-in-the-g7-after-corporation-tax-cut-to-19-per-cent-ippr-finds) *(figures from the search summary; verify)*
- Allas & Zenghelis (Productivity Institute PIP055, May 2025):
  - UK workers have about a third less capital per hour worked than workers in the US, Germany, France and the Netherlands. The gap was about £2 trillion in 2019, and the estimate varies with asset scope and data.
  - UK GFCF averaged just under 18% of GDP in 1993-2024, against about 22% in France and Germany and 21% in the US.
  - Even with about 4pp of GDP more investment, catching up on capital intensity would take almost a century.

  — [PIP055 PDF](https://www.productivity.ac.uk/wp-content/uploads/2025/05/PIP055-The-UKs-capital-gap-15-May-2025.pdf); [summary](https://www.productivity.ac.uk/research/the-uks-capital-gap-a-short-fall-in-the-trillions-of-pounds-that-will-take-decades-to-bridge/)
- Resolution Foundation (as quoted in the same search results): if UK business investment had matched the France/Germany/US average since 2008, GDP would be nearly 4% higher and wages about £1,250 a year higher. Matching it would have required just over 2% of GDP a year more investment. — [Productivity Institute "Mind the capital gap"](https://www.productivity.ac.uk/news/mind-the-capital-gap/) *(RF figure as relayed; the primary RF report was not read)*
- ONS: 2024 business investment +2.0% yet capital services +0.9%, illustrating the investment-to-services wedge. — [ONS bulletin](https://www.ons.gov.uk/economy/economicoutputandproductivity/productivitymeasures/bulletins/growthaccountingmultifactorproductivityestimatesuk/latest)
- Intangibles: Marrano & Haskel estimated UK private intangible spending at about 11% of GDP in 2004 (about £127bn), roughly equal to tangible investment. Haskel's slides show intangible investment rising from about 7% of market GDP (1970) to 14% (2004). — [CEPR DP6287](https://cepr.org/publications/DP6287). Haskel (2024) adds that the UK official R&D deflator rises sharply after 2015, which makes UK real R&D look low compared with other countries. — [Foundation for Science and Technology journal](https://www.foundation.org.uk/Journal/2024/Volume-23-Issue-7/R-D-in-UK-economic-strategy/The-intangible-aspects-of-R-D)

### Inferences
- **Reconciling "NPEL grew ~2%/yr" with flat capital per hour.** Capital deepening = growth of capital *services* minus growth of *hours*. The ONS figures above give the arithmetic:
  - VICS: about 2.05%/yr in 1997-2007, down to about 1.0-1.1%/yr after 2007.
  - Hours: up from 0.52%/yr to 0.75-1.1%/yr, during a strong employment expansion.

  Services growth halved while hours growth roughly doubled, so capital per hour went from +1.5%/yr to about 0.
- **Why investment growth does not translate into services growth.** Several factors are likely; each is inference unless separately tested:
  - Volume growth after 2008 is measured from a trough: NPEL fell sharply in 2008-09 and was flat in 2016-19.
  - The UK investment *rate* is low, so gross investment is a small multiple of depreciation and net investment is thin. Net investment was cited at about 2.7% of GDP in 2024-25 (per PIP055).
  - The investment mix leans to short-lived ICT, software and intangibles, which depreciate quickly.
  - Some business investment is buildings, which carry low user-cost weights in capital services.
- **Testable with free ONS data:** compare NPEL growth with VICS growth, VICS by asset, and net capital stock vs consumption of fixed capital from the ONS "Capital stocks and fixed capital consumption" release.

### Gaps
- No sourced figure was obtained for UK public-sector investment (% GDP) vs the G7. The IMF/OECD public GFCF series were not pulled. Public net investment fell after 2010; this should be verified with OBR/ONS PSF data.
- No consistent current cross-country intangible-investment share was obtained. EU KLEMS & INTANProd (LUISS) is the right source but was not downloaded.
- The World Bank series does not separate business investment; private GFCF (NE.GDI.FPRV.ZS) returned no data for these countries.

## 3. International: was the slowdown common, and how much further did the UK fall?

### Takeaway
The slowdown is common to all advanced economies, but the UK's is among the largest. In PWT 11.0 (whole economy), UK GDP per hour growth fell from 2.15%/yr (1995-2007) to 0.27%/yr (2007-19), a fall of 1.88pp. The average for the US, Germany, France, Italy, Japan, Canada and the Netherlands was about 0.95pp, so the UK fell roughly twice as far. By 2019 the UK was about 20% below its 1995-2007 trend, against about 5.6-14.7% for peers (average about 11%). The UK fell further behind the US on output per hour: 93% in 2007, 85% in 2019 and 81% in 2023 (PPP). Roughly half the UK shortfall is the common slowdown and half is UK-specific. Fernald & Inklaar argue the UK-specific part is modest (about 4pp cumulative) and largely due to industry mix (mining/finance).

### Cited Findings
- **My calculation from PWT 11.0** (GDP per hour = rgdpna/(emp×avh); capital per hour = rnna/hours (capital *stock*, not services); hc = human capital index; TFP = rtfpna) — [PWT](https://www.rug.nl/ggdc/productivity/pwt/):

| | UK | US | Germany | France | Italy | Japan | Canada | Netherlands |
|---|---|---|---|---|---|---|---|---|
| GDP/hr 1970-2007 | 2.39 | 1.75 | 2.84 | 2.66 | 1.96 | 3.09 | 1.29 | 2.12 |
| GDP/hr 1995-2007 | 2.15 | 2.25 | 1.60 | 1.54 | 0.54 | 1.83 | 1.40 | 1.64 |
| GDP/hr 2007-2019 | 0.27 | 1.02 | 0.71 | 0.63 | 0.06 | 0.67 | 0.74 | 0.31 |
| GDP/hr 2007-2023 | 0.29 | 1.22 | 0.67 | 0.33 | 0.07 | 0.62 | 0.57 | 0.33 |
| Slowdown (95-07 to 07-19), pp | −1.88 | −1.23 | −0.89 | −0.91 | −0.48 | −1.16 | −0.66 | −1.33 |
| TFP 1995-2007 | 0.84 | 0.95 | 0.60 | 0.61 | −0.70 | 0.09 | 0.27 | 0.63 |
| TFP 2007-2019 | −0.33 | 0.32 | 0.27 | −0.30 | −0.84 | 0.00 | −0.03 | −0.30 |
| Capital stock/hr 1995-2007 | 1.65 | 1.98 | 1.74 | 1.09 | 1.30 | 2.65 | 1.38 | 1.04 |
| Capital stock/hr 2007-2019 | 0.80 | 0.80 | 0.76 | 1.14 | 1.15 | 0.81 | 1.80 | 0.55 |
| Human capital 1995-2007 | 0.70 | 0.31 | 0.30 | 0.46 | 0.79 | 0.47 | 0.51 | 0.43 |
| Human capital 2007-2019 | 0.29 | 0.21 | 0.11 | 0.60 | 0.63 | 0.34 | 0.25 | 0.41 |
| 2019 level vs 1995-2007 trend | −20.2% | −13.7% | −10.2% | −10.4% | −5.6% | −13.0% | −7.7% | −14.7% |
| 2023 level vs 1995-2007 trend | −25.7% | −15.2% | −13.9% | −17.5% | −7.3% | −17.6% | −12.4% | −18.9% |
| GDP/hr level, % of US (PPP, cgdpo): 2007 / 2019 / 2023 | 93/85/81 | 100 | 100/103/99 | 95/103/93 | 82/84/81 | 73/62/59 | 81/77/74 | 109/101/101 |

  - The UK's TFP swing (+0.84 to −0.33, i.e. −1.17pp) is the largest in this group. US −0.63, Germany −0.33, France −0.91, Netherlands −0.93, Canada −0.30, Japan −0.09, Italy −0.14.
  - The UK's capital-stock-per-hour slowdown (−0.85pp) is similar to the US (−1.18) and Germany (−0.98). France, Italy and Canada did not slow. In PWT, capital deepening is not UK-unique; TFP is the bigger UK-specific element.
  - The UK's pre-2007 trend (2.15%/yr) was high relative to peers. Part of the measured "gap to trend" therefore reflects an unusually strong pre-crisis trend, possibly inflated by finance and North Sea output.
- Fernald & Inklaar (FRBSF WP 2022-07 / CEPR DP17321):
  - The post-2007 UK slowdown is not unique; the US and northern Europe slowed similarly.
  - The common driver was slower TFP; "capital deepening was not an important independent factor."
  - From 1985 to 2007 the UK converged on US/northern European levels, largely through market services; manufacturing lagged.
  - The UK's relative ground lost after 2007 is modest, about 4pp, and largely due to industry weights and mining, "rather than a systematic UK competitiveness problem."

  — [FRBSF](https://www.frbsf.org/research-and-insights/publications/working-papers/2022/03/the-uk-productivity-puzzle-in-an-international-comparative-perspective/); [PDF](https://www.frbsf.org/wp-content/uploads/wp2022-07.pdf)
- Earlier official estimates of the UK gap to its pre-crisis trend: about 16% (BoE, 2014, via a secondary news report) and 18.3% for Q4 2018 output per hour (ONS, 2019, via search summary). In 2014 the UK was "the worst performer of any G7 economy" on the gap-to-trend metric (NIESR-linked commentary). — [GOV.UK quarterly blog 2017](https://quarterly.blog.gov.uk/2017/07/13/charting-productivity-in-the-uk-economy/); [LSE blog](https://blogs.lse.ac.uk/politicsandpolicy/how-to-return-to-growth-and-solve-the-productivity-puzzle) *(secondary)*
- Allas & Zenghelis (2025): UK output per hour is about 15% below Germany and the US and about 10% below France. — [PIP055](https://www.productivity.ac.uk/wp-content/uploads/2025/05/PIP055-The-UKs-capital-gap-15-May-2025.pdf)

### Inferences
- The evidence supports "global slowdown plus a UK-specific extra":
  - Peers' average slowdown was about 0.95pp/yr; the UK's was 1.88pp/yr in PWT and 2.2pp/yr in the ONS market sector.
  - By trend gap, the UK is about 20% below trend against a peer average of about 11% in 2019.
  - Conclusion: roughly half common, half UK-specific.
- Fernald & Inklaar's smaller UK-specific estimate (about 4pp) comes from benchmarking against peers' *actual* post-2007 path and from adjusting for industry mix. The two views partly reconcile if the UK-specific excess is concentrated in finance and North Sea extraction, both of which had inflated pre-2007 trends.
- PWT's split differs from ONS's. PWT uses the whole economy, capital *stock* rather than services, and hc from years of schooling. PWT shows UK capital per hour still growing at 0.8%/yr in 2007-19, while ONS capital *services* per hour were flat. Asset-mix and service-weighting effects are the likely cause, which is consistent with the ICT/short-life asset explanation in section 2.
- PWT labour share for the UK in 2019 is 0.608 (a different definition from the project's ~57.6-57.9%).

### Gaps
- Conference Board Total Economy Database: free, but registration is required for download, so it was not pulled.
- OECD Compendium figures: the API was down, so they were not pulled.
- EU KLEMS growth accounts by country (which give capital *services* and labour composition on a consistent basis) were not downloaded. This is the best next step for a like-for-like ONS-style international decomposition.

## 4. Cost of capital, rates, short-termism, pension funds, capital allowances

### Takeaway
The strongest quantified UK-specific investment shock since 2016 is Brexit uncertainty. The latest estimates put UK investment 12-18% lower and productivity 3-4% lower by 2025. Tax incentives (super-deduction, full expensing) have modest estimated effects: the OBR expects about a 1.2% average boost to business investment from permanent full expensing, and found the super-deduction mostly shifted timing. The retreat of pension funds from UK equities is large: 53% of assets in 1997 to about 4.4% in 2024. Its causal link to UK capex has not been quantified in sources found here (opinion and hypothesis, not evidence).

### Cited Findings
- Bloom, Bunn, Mizen, Thwaites et al. (NBER WP 34459, Nov 2025): by 2025 Brexit had reduced UK GDP by 6-8%, investment by 12-18%, employment by 3-4% and productivity by 3-4%. Much of the post-2016 investment weakness is attributed to uncertainty. This is based on a synthetic counterfactual from other countries. — [NBER Digest](https://www.nber.org/digest/202602/measuring-brexits-economic-toll-united-kingdom)
- Bloom et al. (2019, BoE WP / NBER w26218): Brexit anticipation reduced investment by about 11% over the three years after the referendum and productivity by 2-5%. — [Bank of England WP](https://www.bankofengland.co.uk/working-paper/2019/the-impact-of-brexit-on-uk-firms); [NBER w26218](https://www.nber.org/papers/w26218)
- Capital allowances:
  - The OBR found that the super-deduction (2021-23) brought forward some qualifying investment but "does not seem to have significantly boosted overall business investment." Its peak-effect estimate was revised from 10% (2021) to about 5%.
  - In the Autumn 2023 outlook, the OBR put permanent full expensing at about +£3bn a year (+1.2% of business investment on average).

  — [OBR box](https://obr.uk/box/the-impact-of-corporation-tax-changes-on-business-investment/)
- HMRC-commissioned survey: the super-deduction influenced investment behaviour of 19% of surveyed businesses in 2021/22 and 29% in 2022/23 (timing, amount or additional investments). A full HMRC evaluation needs 2021-23 tax returns. — [RSM summary of HMRC research](https://www.rsmuk.com/insights/tax-voice/hmrc-research-on-capital-allowance-claims); [Parliament written question](https://questions-statements-api.parliament.uk/api/writtenquestions/questions/1455152)
- CBI/Oxford Economics claim permanent full expensing could raise the business investment level by 21% by 2030/31. This is an advocacy estimate, far above the OBR's. — [CBI](https://cbi.org.uk/articles/how-a-permanent-investment-deduction-could-boost-the-economy)
- IPPR: UK business investment fell to the lowest in the G7 after corporation tax was cut to 19%. This is evidence against low headline CT rates being sufficient (correlational). — [IPPR](https://www.ippr.org/media-office/uk-business-investment-fell-to-lowest-rate-in-the-g7-after-corporation-tax-cut-to-19-per-cent-ippr-finds)
- Pension funds:
  - New Financial: UK pension funds' allocation to UK equities fell to 4.4% in 2024 (6.1% the prior year).
  - In 1997, 73% of assets were in equities and 53% in UK equities; by 2021 these were 27% and 6%.
  - DC schemes hold 4.9% in UK equities, against a global average domestic-equity share of 13%.

  — [New Financial "A mechanical drag on UK equities"](https://www.newfinancial.org/reports/a-mechanical-drag-on-uk-equities); [Crowdfund Insider summary](https://www.crowdfundinsider.com/2024/09/229715-bringing-up-the-rear-percent-of-assets-uk-pension-funds-dedicates-to-uk-equities-sinks-to-4-4/); [Bloomberg 2023](https://www.bloomberg.com/news/articles/2023-03-17/uk-pension-funds-flee-the-equity-market-adding-to-london-woes)

### Inferences
- The timing fits the data. ONS capital per hour fell in 2010-15 (post-crisis credit and austerity) and recovered only to its 2007 level by 2019 (Brexit uncertainty). A 12-18% investment shortfall since 2016 maps plausibly onto a slower capital services stock.
- The pension-fund and short-termism channel is mostly argument, not measured effect. Listed UK firms are a minority of business investment, and global capital is mobile, so the causal size is uncertain.

### Gaps
- No quantified UK estimate was found of the user cost of capital or hurdle rates vs risk-free rates after 2008. The Bank of England Decision Maker Panel and old BoE hurdle-rate surveys are possible sources but were not retrieved.
- No study was found that measures the effect of pension-fund reallocation on UK corporate investment.
- No direct evidence was gathered on corporate short-termism (e.g. Davies, Haldane et al. 2014 BoE, "Measuring the costs of short-termism"). This was not retrieved, so it is not cited.

## 5. Downloadable data: URLs, series and access

### Takeaway
All core UK series are free from ONS without registration. PWT and the World Bank are free direct downloads. The OECD SDMX API is free but was erroring at the time of writing. The Conference Board TED needs a free registration. EU KLEMS/INTANProd is free from LUISS.

### Cited Findings
- **ONS MFP / growth accounting (annual, market sector, 1970-2024; 18 tables by industry)**: [growthaccountingannualuk](https://www.ons.gov.uk/economy/economicoutputandproductivity/productivitymeasures/datasets/growthaccountingannualuk). Direct file: `https://www.ons.gov.uk/file?uri=/economy/economicoutputandproductivity/productivitymeasures/datasets/growthaccountingannualuk/current/mfpannual2024q4.xlsx`. Quarterly: [growthaccountingquarterlyuk](https://www.ons.gov.uk/economy/economicoutputandproductivity/productivitymeasures/datasets/growthaccountingquarterlyuk). These are official statistics in development; ONS lists the next release as 27 Nov 2025. — [ONS bulletin](https://www.ons.gov.uk/economy/economicoutputandproductivity/productivitymeasures/bulletins/growthaccountingmultifactorproductivityestimatesuk/latest)
- **ONS Volume Index of Capital Services (VICS)**: [annual](https://www.ons.gov.uk/economy/economicoutputandproductivity/productivitymeasures/datasets/productivityoverviewforvolumeindexcapitalservicesvicsannualuk), [quarterly](https://www.ons.gov.uk/economy/economicoutputandproductivity/productivitymeasures/datasets/productivityoverviewforvolumeindexcapitalservicesvicsquarterlyuk). — [ONS bulletin](https://www.ons.gov.uk/economy/economicoutputandproductivity/productivitymeasures/bulletins/growthaccountingmultifactorproductivityestimatesuk/latest)
- **ONS Compositionally Adjusted Labour Input (CALI)**: [market sector annual](https://www.ons.gov.uk/economy/economicoutputandproductivity/productivitymeasures/datasets/compositionallyadjustedlabourinputcalifortheproductivityoverviewannualmarketsectoruk), [whole economy annual](https://www.ons.gov.uk/economy/economicoutputandproductivity/productivitymeasures/datasets/compositionallyadjustedlabourinputcalifortheproductivityoverviewannualwholeeconomyuk). — [ONS bulletin](https://www.ons.gov.uk/economy/economicoutputandproductivity/productivitymeasures/bulletins/growthaccountingmultifactorproductivityestimatesuk/latest)
- **ONS business investment**: NPEL (business investment CVM SA £m), already used by the project; see the ONS business investment bulletin. — [ONS business investment](https://www.ons.gov.uk/economy/grossdomesticproductgdp/bulletins/businessinvestment/januarytomarch2023revisedresults)
- **Penn World Table 11.0** (to 2023; Stata `pwt110.dta` at [dataverse.nl/api/access/datafile/554030](https://dataverse.nl/api/access/datafile/554030); Excel/Stata links on the GGDC page). — [PWT](https://www.rug.nl/ggdc/productivity/pwt/)
- **World Bank WDI**: GFCF % GDP `NE.GDI.FTOT.ZS` via the JSON API (no key). — [World Bank](https://data.worldbank.org/indicator/NE.GDI.FTOT.ZS)
- **OECD Productivity Database (SDMX)**: dataflows `OECD.SDD.TPS,DSD_PDB@DF_PDB_GR,1.0` (growth), `DSD_PDB@DF_PDB_LV,1.0` (levels), `DSD_PDB@DF_PDB_ISIC4_I4` (industry), `DSD_PDB@DF_PDB_ULC_Q` (ULC). The key has 9 dimensions (REF_AREA.FREQ.MEASURE.ACTIVITY.UNIT_MEASURE.PRICE_BASE.TRANSFORMATION.ASSET_CODE.CONVERSION_TYPE), endpoint `https://sdmx.oecd.org/public/rest/data/...`. Verified via the dataflow/DSD listing at `https://sdmx.oecd.org/public/rest/dataflow/all`. Data queries returned HTTP 500 on 2026-11-02, so retry later or use the OECD Data Explorer UI.
- **Fernald-Inklaar replication** uses EU KLEMS / GGDC industry data. — [FRBSF WP 2022-07](https://www.frbsf.org/wp-content/uploads/wp2022-07.pdf)

### Inferences
- The best free test of "global vs UK-specific" with *capital services* (not stocks) is EU KLEMS & INTANProd (euklems-intanprod-llee.luiss.it). It covers the UK, US, Germany, France, Italy, the Netherlands and Japan with tangible and intangible capital and labour composition, on a basis comparable to ONS.

### Gaps
- EU KLEMS & INTANProd and Conference Board TED URLs were not verified in this session; the LUISS domain is from prior knowledge. ONS capital stocks and consumption of fixed capital dataset IDs were not retrieved.
