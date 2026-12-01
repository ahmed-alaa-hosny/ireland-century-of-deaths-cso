# A century of Irish deaths: tuberculosis, heart disease and cancer, 1922 to 2023

![Share of all deaths by cause](century_share_chart.png)

![Death rates per 100,000, log scale](century_rates_chart.png)

**Independent learning exercise** on public data (CSO PxStat table VSD56, deaths and death rate per 100,000 by cause of death and sex). Not employer work, no personal or patient data.

## Question
Ireland registered 44,547 deaths in 1922 and 35,649 in 2023, with a population that grew from about 3.0 million to 5.3 million. How did the three big cause groups (tuberculosis, heart disease, cancer) change over that century in count, in rate per 100,000 people, and in share of all deaths, and what can this table not tell us?

## Findings
- **All causes:** the crude death rate fell from 1,474.1 per 100,000 in 1922 to 675.0 in 2023, **-54%**. The count fell less (44,547 to 35,649, -20%) because the population grew.
- **Tuberculosis:** 4,614 deaths (10.4% of all deaths) and 152.7 per 100,000 in 1922; 14 deaths (0.04%) and 0.3 per 100,000 in 2023. The rate fell about **509-fold**. Most of the fall came early: 2,380 deaths in 1950, 468 in 1960.
- **Heart disease:** 152.5 per 100,000 in 1922, peaking at **412.3 in 1966**, and 125.3 in 2023. Its share of all deaths peaked later, at 34.96% in 1985, and was 18.6% in 2023.
- **Cancer:** 2,523 deaths (5.7% of all deaths) and 83.5 per 100,000 in 1922; 10,221 deaths (28.7%) and 193.5 per 100,000 in 2023. The rate **2.3 times higher**, the share **five times higher**. Cancer's share passed heart disease's in 2003, and peaked at 30.4% in 2014.
- The three groups together were 26.4% of all deaths in 1922, peaked at 56.7% in 1990 and were 47.3% in 2023. In 1922 most deaths were in the other causes this table does not break out.

The gap between the rate change and the share change is the point: cancer's death rate roughly doubled, but its share of all deaths rose five-fold, because the all-cause death rate halved.

## Validation
- Every year from 1922 to 2023 has both a count and a rate for all four groups (the script asserts this).
- The three cause groups never exceed all causes in any year (asserted).
- **Count and rate imply the same population.** Each cause's count divided by its rate gives a population; all four groups must give the same one. In the 64 years where all four groups have at least 100 deaths, the four implied populations agree within **1.6%** (worst year 1985, where tuberculosis had 115 deaths and a rate rounded to 3.2 per 100,000). Where a group is very small the published rate's rounding makes the implied population drift a long way (up to 41% in 2019, tuberculosis with 7 deaths), so those years are not used for this check.
- The implied population is about 3.02 million in 1922 and 5.28 million in 2023, which is the size and direction of change you would expect over the century.

## Limits
- **These are crude rates, not age-standardised.** Ireland's population aged heavily over the century. An older population raises cancer and heart disease rates without any change in an individual's risk, so "the cancer death rate doubled" is not "a person's risk doubled". This table cannot separate the two.
- **Cause definitions changed.** A century of ICD revisions means "heart disease" and "cancer" in 1922 are not the same groupings as today. Numbers can move between groups for coding reasons, and part of any long-run change is a change in how deaths were classified and diagnosed.
- **Registration was less complete in the 1920s** than it is now, which flatters early rates downward and shares in either direction.
- **The three groups are not the whole picture:** they cover between 26% and 57% of all deaths depending on the year, so a rising share can come from other causes falling.
- Deaths are by year of occurrence, both sexes, all ages, at State level. The all-cause count rose in 2020 and 2021 (32,190 in 2019, 35,336 in 2021); this table does not say why.
- No causal claim is made. The data shows what changed, not why tuberculosis fell or heart disease peaked.

## Files
- `century_deaths_analysis.py`: downloads VSD56 from the CSO PxStat API (uses the included CSV if present), runs the checks, writes the CSVs and both charts.
- `VSD56_allsexes_4causes.csv`: the rows of the CSO table this analysis uses (both sexes, the four cause groups, 1922 to 2023), copied unchanged. The full table is 2,448 rows and 246 KB; the script downloads it if `VSD56.csv` is not present.
- `deaths_per_year.csv`, `death_rates_per_100k.csv`, `share_of_all_deaths_pct.csv`, `implied_population_check.csv`: derived tables.
- `century_share_chart.png`, `century_rates_chart.png`: the charts above.
- `theme.py`: shared dark navy chart theme.

Source: CSO PxStat table VSD56, "Deaths Occurring", deaths and death rate per 100,000 persons by cause of death and sex, 1922 to 2023. Downloaded from `https://ws.cso.ie/public/api.restful/PxStat.Data.Cube_API.ReadDataset/VSD56/CSV/1.0/en`. Table last updated 8 July 2026.
