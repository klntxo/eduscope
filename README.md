# EduScope: who makes it to secondary school?

**10Alytics Hackathon 2026 · Track 3: Education (SDG 12)**

🔗 **Live dashboard:** https://klntxo.github.io/eduscope/

## The problem
257 million children and young people are out of school, and the number has barely moved since 2016. The biggest loss happens between primary and secondary school: in Mozambique, 92 of every 100 primary-age children are enrolled, but only 19 of every 100 secondary-age children. In the 10 highest-risk countries, only **29 of every 100** children enrolled in primary carry on to secondary (median of 110 countries: 86). The books, classrooms and teacher time spent on the rest stop short of a finished education, so resources are underused (SDG 12).

## What EduScope does
A decision tool for education ministries, donors and NGOs:
1. **See the drop-off:** two grids of 100 children show who is in primary vs secondary school in any of 110 countries.
2. **What-if simulator:** close part of the drop-off and see the learning it could recover.
3. **Where to act first:** a scatter plot of all countries plus rankings by overall risk, girls left behind, and number out of school.
4. **Print country brief:** a one-page PDF for any country with its situation, a scenario and suggested focus areas, ready for a ministry meeting.
5. **EduBot:** ask questions in plain words and get answers straight from the data (rule-based, never makes up a number).

## Key findings
- Primary→secondary drop-off is strongly linked to lower learning (**r = −0.81**).
- Our Random Forest predicts learning-adjusted years of school with **R² 0.85 on countries it hadn't seen** (5-fold cross-validation, typical error ±0.8 years).
- Highest-risk countries: Mozambique, Chad, Angola, Central African Republic, Niger.
- Closing half of the drop-off in the top 10 goes with about **+2.7 learning-adjusted years** on average. See [IMPACT.md](IMPACT.md).

## Repository
| File | Deliverable |
|---|---|
| `index.html` | Interactive dashboard and working prototype (single file, no install) |
| `eduscope_analysis.ipynb` | Notebook: cleaning, EDA, risk score, model, impact (outputs included) |
| `analysis.py` | Same pipeline as a script; regenerates every output |
| `eduscope_model.joblib` | Trained Random Forest model |
| `eduscope_processed.csv` | Cleaned dataset, one row per country |
| `eduscope_data.json` | Data embedded in the dashboard |
| `IMPACT.md` | Impact assessment |
| `*_children.csv`, `*_years.csv`, `*_gap.csv`, `*_share.csv` | The four raw Track 3 datasets |

## Method
- **Data:** the four 10Alytics Track 3 datasets (Our World in Data, from UNESCO and the World Bank), latest value per country since 2010.
- **Risk score:** 40% drop-off + 40% learning deficit + 20% out-of-school volume (log), each scaled 0–1.
- **Model:** scikit-learn `RandomForestRegressor`, graded with 5-fold cross-validation; a linear baseline scores R² 0.83.
- **Simulator:** each +1 pt of secondary enrolment goes with +0.094 learning-adjusted years (linear fit across 110 countries; a correlation, not a forecast).

**Limits:** Nigeria and DR Congo have no recent data in these files; data years vary by country (2010–2020).

## Run it
```bash
pip install pandas numpy scikit-learn joblib
python analysis.py          # prints metrics + top 10, rewrites the outputs
```
Open `eduscope_analysis.ipynb` in Jupyter or VS Code to see the full analysis, or view it directly on GitHub.

## Team
Sng Kia Lent · [sister's name] · [Abdul's name]
