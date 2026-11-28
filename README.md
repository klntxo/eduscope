# EduScope: Retention & Learning Decision Tool

**10Alytics Hackathon 2026 · Track 3: Education (SDG 12)**

🔗 **Live dashboard:** https://klntxo.github.io/eduscope/

## The problem
257 million children and young people are out of school. Many more are in school without learning much. The biggest loss happens between primary and secondary school: in Mozambique, 91.5% of primary-age children are enrolled, but only 19.3% of secondary-age children are. Books, classrooms and teacher time spent on children who drop out before secondary don't lead to a finished education, so those resources are underused (SDG 12).

## What EduScope does
An interactive tool for education ministries and NGOs:
1. **Country inspector** for primary vs. secondary enrolment, drop-off, Learning-Adjusted Years of School (LAYS), and out-of-school numbers with the female share
2. **Retention what-if simulator** to see how many learning years a country could recover by closing part of its drop-off
3. **Priority ranking** of 110 countries by a composite risk score
4. **EduBot**, a Q&A assistant that answers only from the dataset

## Key findings
- Primary→secondary drop-off is strongly linked to lower learning outcomes (**r = −0.81**)
- Our Random Forest predicts LAYS with **R² 0.85** on countries it hadn't seen (5-fold cross-validation, typical error ±0.8 years)
- Secondary net enrolment carries **~89%** of the model's importance
- Top priority countries: Mozambique, Chad, Angola, Central African Republic, Niger

## Method
- **Data:** the four 10Alytics Track 3 datasets (Our World in Data / World Bank / UNESCO), latest value per country since 2010
- **Risk score:** 40% drop-off + 40% learning deficit + 20% out-of-school volume (log), each scaled 0–1
- **Model:** scikit-learn `RandomForestRegressor`, evaluated with 5-fold cross-validation
- **Simulator:** each +1 pt of secondary enrolment goes with +0.094 LAYS (linear fit across 110 countries; a correlation, not a guaranteed effect)

**Limitations:** Nigeria and DR Congo have no recent data in these files, and data years vary by country (2010–2020).

## Files
| File | What it is |
|---|---|
| `index.html` | The dashboard (single file, runs in any browser) |
| `analysis.py` | Data cleaning, risk score, model and cross-validation |
| `*.csv` | The four Track 3 datasets |

## Run the analysis
```bash
pip install pandas numpy scikit-learn
python analysis.py
```
It prints the model metrics and the top 10 countries, and writes `eduscope_data.json`.

## Team
Sng Kia Lent · [sister's name] · [Abdul's name]
