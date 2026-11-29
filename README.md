<p align="center">
  <img src="docs/banner.png" alt="EduScope: 92 start primary school, 19 reach secondary" width="100%">
</p>

<h1 align="center">
  <img src="docs/logo.png" alt="" width="44" align="center"> EduScope
</h1>

<p align="center"><b>Who makes it to secondary school?</b><br>
A decision tool that shows where children drop out between primary and secondary school, what keeping them could recover, and where to act first.</p>

<p align="center">
  <a href="https://klntxo.github.io/eduscope/"><img src="https://img.shields.io/badge/Live%20demo-klntxo.github.io%2Feduscope-2A4A9C?style=for-the-badge" alt="Live demo"></a>
  <a href="EduScope_demo.mp4"><img src="https://img.shields.io/badge/Demo%20video-64%20seconds-D23F4B?style=for-the-badge" alt="Demo video"></a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/10Alytics%20Global%20Hackathon-2026-1C2333" alt="10Alytics Global Hackathon 2026">
  <img src="https://img.shields.io/badge/Track%203-Education-2A4A9C" alt="Track 3: Education">
  <img src="https://img.shields.io/badge/SDG-12-2E7D55" alt="SDG 12">
  <img src="https://img.shields.io/badge/Model-R%C2%B2%200.85%20(cross--validated)-5B6476" alt="Model R² 0.85">
</p>

<p align="center">
  <a href="#the-problem">Problem</a> ·
  <a href="#what-eduscope-does">Features</a> ·
  <a href="#key-findings">Findings</a> ·
  <a href="#how-it-works">How it works</a> ·
  <a href="#submission-files">Files</a> ·
  <a href="#deployment">Deployment</a> ·
  <a href="#team">Team</a>
</p>

---

## The problem

257 million children and young people are out of school, and the number has barely moved since 2016. The biggest loss happens at one moment: the move from primary to secondary school.

> In Mozambique, **92** of every 100 primary-age children are in school. At secondary age, only **19** are.

In the 10 highest-risk countries, only **29 of every 100** children enrolled in primary carry on to secondary (median of 110 countries: 86). The books, classrooms and teacher time spent on the rest stop short of a finished education, so resources go unused (SDG 12). And those same 10 countries are **all among the 25% most climate-vulnerable** in the world, the places that most need climate and resource skills.

**Who it's for:** education ministries, donors and NGOs. Think of *Amina* (a persona), a planning officer at Mozambique's Ministry of Education with a fixed budget, scattered reports, a slow connection and 20 minutes with the minister.

## What EduScope does

<img src="docs/dashboard.png" alt="EduScope dashboard showing Mozambique's dot grids and the what-if simulator" width="100%">

| | Feature | What it answers |
|---|---|---|
| 🟦 | **See the drop-off**: two grids of 100 children, for any of 110 countries | *How bad is it here?* |
| 🟩 | **What if more stayed?**: drag a slider and watch children come back as green dots | *What could it achieve?* |
| 🟥 | **The ten countries losing the most children**, plus a scatter plot and rankings by risk, girls left behind, out-of-school numbers and climate | *Where do we act first?* |
| 📄 | **Print country brief**: a one-page PDF with the situation, a scenario and suggested focus areas | *How do we make the case?* |
| 💬 | **EduBot**: questions in plain words, answered straight from the data (rule-based, never makes up a number) | *Can I just ask?* |

<table>
  <tr>
    <td width="50%"><img src="docs/ten-countries.png" alt="Ten mini dot grids for the countries losing the most children"><br><sub><b>The ten countries losing the most children.</b> Each grid is 100 secondary-age children.</sub></td>
    <td width="50%"><img src="docs/country-brief.png" alt="One-page country brief for Mozambique"><br><sub><b>One-page country brief.</b> Every one of the 110 countries fits on a single A4 page.</sub></td>
  </tr>
  <tr>
    <td width="50%"><img src="docs/where-to-act.png" alt="Scatter plot and climate ranking"><br><sub><b>Where to act first.</b> Bottom right = most drop-off, least learning.</sub></td>
    <td width="50%"><img src="docs/edubot.png" alt="EduBot answering a climate question and a comparison"><br><sub><b>EduBot.</b> Answers come only from the data.</sub></td>
  </tr>
</table>

## Key findings

| Finding | Number |
|---|---|
| Primary pupils who carry on to secondary in the 10 highest-risk countries | **29 of 100** (median of 110 countries: 86) |
| Link between drop-off and learning | **r = −0.81**: bigger drop-off, less learning |
| Highest-risk countries that are also among the 25% most climate-vulnerable | **10 of 10** (risk vs climate: r = 0.83) |
| Random Forest predicting learning-adjusted years, on countries it never saw | **R² 0.85**, typical error ±0.8 years |
| Closing half the drop-off in the top 10 | 29 → **65** of 100 carry on, about **+2.7** learning-adjusted years |

<table>
  <tr>
    <td width="50%"><img src="docs/chart-cliff.png" alt="Primary vs secondary enrolment for the 12 highest-risk countries"></td>
    <td width="50%"><img src="docs/chart-climate.png" alt="Education risk score against ND-GAIN climate vulnerability"></td>
  </tr>
</table>

Full impact estimates: **[IMPACT.md](IMPACT.md)**

## How it works

1. **Data:** the four 10Alytics Track 3 datasets (Our World in Data, from UNESCO and the World Bank), using the latest value per country since 2010 → 110 countries. Plus the **ND-GAIN Country Index** (University of Notre Dame, 2024) for climate vulnerability and readiness, shown beside the risk score rather than mixed into it.
2. **Risk score:** 40% primary-to-secondary drop-off + 40% learning deficit + 20% out-of-school numbers (log scale), each scaled 0–1. With equal weights the top 10 is identical.
3. **Model:** scikit-learn `RandomForestRegressor`, graded with 5-fold cross-validation on countries it hadn't seen (linear baseline: R² 0.83).
4. **Simulator:** each +1 point of secondary enrolment goes with +0.094 learning-adjusted years (linear fit across 110 countries). It's a correlation, not a forecast, and the dashboard says so.

<img src="docs/chart-model.png" alt="Model predictions vs actual, and feature importance" width="100%">

**Limits we state openly:** Nigeria and DR Congo, two of the largest out-of-school populations, have no recent data in these files. Data years vary by country (2010–2020). ND-GAIN has no data for South Sudan, Palestine or Macao. The datasets hold no cost data, so we don't claim money saved.

## Submission files

| Deliverable | File |
|---|---|
| Project proposal | [`EduScope_proposal.pdf`](EduScope_proposal.pdf) |
| Pitch deck | [`EduScope_pitch_deck.pdf`](EduScope_pitch_deck.pdf) |
| Demo video | [`EduScope_demo.mp4`](EduScope_demo.mp4) |
| Interactive dashboard and working prototype | [`index.html`](index.html), live at [klntxo.github.io/eduscope](https://klntxo.github.io/eduscope/) |
| Notebook: cleaning, EDA, model, impact | [`eduscope_analysis.ipynb`](eduscope_analysis.ipynb) |
| Python pipeline | [`analysis.py`](analysis.py) |
| Trained model | [`eduscope_model.joblib`](eduscope_model.joblib) |
| Processed dataset | [`eduscope_processed.csv`](eduscope_processed.csv), [`eduscope_data.json`](eduscope_data.json) |
| Raw datasets | `out_of_school_children.csv`, `learning_adjusted_years.csv`, `gender_edu_gap.csv`, `basic_edu_share.csv`, `ndgain_vulnerability.csv`, `ndgain_readiness.csv` |
| Impact assessment | [`IMPACT.md`](IMPACT.md) |

## Deployment

The dashboard is a single static file (`index.html`) with the data built in: no server, database or login, so it's free to host and loads on a phone or a slow connection.

**Live:** deployed with GitHub Pages from the `main` branch, root folder, at **https://klntxo.github.io/eduscope/**

**Deploy your own copy**
1. Fork or clone this repository.
2. Go to **Settings → Pages**, set **Source** to *Deploy from a branch*, choose **main** and **/(root)**, then **Save**.
3. After 1–2 minutes the site is live at `https://<your-username>.github.io/eduscope/`.

**Run locally:** open `index.html` in any browser.

**Update the data**
```bash
pip install pandas numpy scikit-learn joblib
python analysis.py   # prints metrics and the top 10, rewrites eduscope_data.json, the CSV and the model
```
Then replace the `const DATA = [...]` and `const METRICS = {...}` lines in `index.html` with `countries` and `metrics` from `eduscope_data.json`, and commit. GitHub Pages redeploys automatically.

## Team

**LumiBun Studios**

| Name | Role |
|---|---|
| Sng Kia Lent | Team lead, dashboard design and build, demo video |
| Sng Kia Hng | Proposal, pitch deck and presentation |
| Abdul Qabid Siaka | Climate data integration (ND-GAIN) and analysis checks |

<p align="center"><sub>Built for the 10Alytics Global Hackathon 2026, Track 3: Education (SDG 12).</sub></p>
