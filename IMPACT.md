# Impact assessment

How EduScope helps cut wasted education resources (SDG 12) and improve primary-to-secondary retention. All figures come from the four Track 3 datasets; see `eduscope_analysis.ipynb` for the code behind each number.

## The waste we measure

When a child enrols in primary school but never reaches secondary, the books, classrooms and teacher time spent on them stop short of a finished education. We measure this with the **transition rate**: of every 100 children enrolled at primary age, how many are enrolled at secondary age.

| | Carry on to secondary, per 100 |
|---|---|
| Median of all 110 countries | **86** |
| Average of the 10 highest-risk countries | **29** |

In the 10 highest-risk countries, about **71 of every 100** children the system enrols in primary don't continue. That is the resource gap EduScope points at.

## Where the climate need is greatest

Using the ND-GAIN Country Index (University of Notre Dame, 2024), **all 10 of the highest education-risk countries are among the 25% most climate-vulnerable** of the 107 countries with data, and the EduScope risk score correlates with climate vulnerability at **r = 0.83**. Chad is the 2nd most climate-vulnerable country in the data, with Burundi and Rwanda close behind. Keeping children in school through the transition is also how these countries build the climate and resource literacy SDG 12 calls for, so the country brief adds a climate-resilience focus area wherever a country is in that top 25%.

## Who could benefit

- **26.3 million** children and youth are out of school in the 10 highest-risk countries alone (latest year available per country).
- **13 countries** score as critical risk (70+), with **29 million** children and youth out of school between them.
- The direct users are **ministries of education, donors and NGOs** that decide where retention and learning money goes. EduScope ranks 110 countries, so it works for global programmes and for national planners.

## Scenario: closing part of the drop-off

Across 110 countries, each +1 point of secondary enrolment goes with **+0.094 learning-adjusted years of school** (LAYS). Applying that slope to the 10 highest-risk countries:

| Scenario | Carry on to secondary (avg, of 100) | Learning gained (avg) |
|---|---|---|
| Today | 29 | — |
| Close 25% of the drop-off | 47 | **+1.4 learning-adjusted years** |
| Close 50% of the drop-off | 65 | **+2.7 learning-adjusted years**, about 41% of the gap to high-income countries (10.8) |

| # | Country | Carry on to secondary (now → 25% → 50% closed) | LAYS now | LAYS if 25% closed | LAYS if 50% closed | Out of school |
|---|---|---|---|---|---|---|
| 1 | Mozambique | 21 → 41 → 61 | 4.47 | 6.17 | 7.87 | 2.15M |
| 2 | Chad | 26 → 44 → 63 | 2.83 | 4.11 | 5.38 | 2.51M |
| 3 | Angola | 15 → 36 → 57 | 4.23 | 5.75 | 7.26 | 2.40M |
| 4 | Central African Republic | 21 → 40 → 60 | 2.70 | 3.94 | 5.18 | 0.74M |
| 5 | Niger | 31 → 48 → 65 | 2.68 | 3.74 | 4.80 | 3.62M |
| 6 | Ethiopia | 36 → 52 → 68 | 4.35 | 5.61 | 6.88 | 10.30M |
| 7 | Rwanda | 38 → 53 → 69 | 3.93 | 5.31 | 6.70 | 0.55M |
| 8 | Burundi | 30 → 47 → 65 | 5.16 | 6.69 | 8.23 | 0.84M |
| 9 | Sierra Leone | 34 → 51 → 67 | 4.85 | 6.32 | 7.79 | 0.72M |
| 10 | Burkina Faso | 39 → 55 → 70 | 4.53 | 5.65 | 6.77 | 2.51M |

**How to read this:** the slope is a correlation across countries, not a forecast for any one country, so these are orders of magnitude to guide priorities, not promised results.

## How EduScope turns this into action

1. **Prioritise:** the risk ranking and scatter plot show where retention support pays off most (high drop-off, low learning).
2. **Target girls:** the "Girls left behind" ranking finds countries where boys lead secondary enrolment by 10+ points (Togo, Yemen, Guinea, Chad, Côte d'Ivoire).
3. **Plan:** the what-if simulator shows what closing part of the drop-off could recover.
4. **Act:** the one-page country brief (Print country brief) gives a ministry or NGO the situation, a scenario and suggested focus areas. These include moving spending from single-use printed materials to reusable learning kits and adding sustainability topics to the secondary curriculum.

## Scalability

- One static HTML file with no server or login, so it runs on any phone or low-bandwidth connection and is free to host.
- `analysis.py` rebuilds everything when new data is released (UNESCO and World Bank update yearly).
- The same method works below country level (region or district) wherever enrolment and learning data exist.

## Limits

- Nigeria and DR Congo, two of the largest out-of-school populations, have no recent data in these files.
- Data years differ by country (enrolment 2010–2019, LAYS mostly 2020).
- ND-GAIN has no data for South Sudan, Palestine or Macao.
- The datasets have no cost or tonnage data, so we don't claim money or materials saved. The next step would be adding national education spending data to convert the transition gap into dollars.
