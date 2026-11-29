"""EduScope analysis: 10Alytics Hackathon, Education Track (SDG 12).

Loads the four Track 3 CSVs plus the ND-GAIN climate index (vulnerability and readiness), builds one row per country (latest year since 2010),
scores primary-to-secondary retention risk, and trains a Random Forest to predict
Learning-Adjusted Years of School (LAYS). Model quality is reported with 5-fold
cross-validation (scores on data the model has NOT seen), not training fit.

Run:  python analysis.py
  -> prints metrics + top 10
  -> writes eduscope_data.json (feeds the dashboard), eduscope_processed.csv
     (one cleaned row per country) and eduscope_model.joblib (trained model)

Load the model later:
  import joblib; m = joblib.load("eduscope_model.joblib"); m["model"].predict(X[m["features"]])
"""
import json

import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import KFold, cross_val_predict
from sklearn.preprocessing import MinMaxScaler

FEATURES = ["pri_net", "sec_net", "pri_to_sec_drop", "sec_gender_gap", "no_edu_filled"]


def _latest(df, min_year, subset=None):
    sub = df[df["Code"].notna() & (df["Code"] != "OWID_WRL") & (df["Year"] >= min_year)].copy()
    if subset:
        sub = sub.dropna(subset=subset)
    return sub.sort_values("Year").groupby("Code").last().reset_index()


def load_and_model(
    oos_path="out_of_school_children.csv",
    lays_path="learning_adjusted_years.csv",
    gap_path="gender_edu_gap.csv",
    share_path="basic_edu_share.csv",
    vuln_path="ndgain_vulnerability.csv",
    ready_path="ndgain_readiness.csv",
    min_year=2010,
):
    oos = pd.read_csv(oos_path)
    lays = pd.read_csv(lays_path)
    gap = pd.read_csv(gap_path)
    share = pd.read_csv(share_path)

    # Out-of-school: col 3 = male, col 4 = female
    oos["total_oos"] = oos.iloc[:, 3] + oos.iloc[:, 4]
    oos["female_oos_pct"] = np.where(oos["total_oos"] > 0, oos.iloc[:, 4] / oos["total_oos"] * 100, np.nan)
    oos_latest = _latest(oos, min_year, subset=["total_oos"]).rename(columns={"Year": "oos_year"})

    lays_latest = _latest(lays, min_year).rename(columns={"Year": "lays_year"})

    # Enrolment: col 5 = sec male, 6 = sec female, 7 = pri female, 8 = pri male
    gap["pri_net"] = (gap.iloc[:, 7] + gap.iloc[:, 8]) / 2
    gap["sec_net"] = (gap.iloc[:, 5] + gap.iloc[:, 6]) / 2
    gap["pri_to_sec_drop"] = gap["pri_net"] - gap["sec_net"]
    gap["sec_gender_gap"] = gap.iloc[:, 5] - gap.iloc[:, 6]  # + = boys ahead, - = girls ahead
    gap_latest = _latest(gap, min_year, subset=["pri_to_sec_drop"]).rename(columns={"Year": "enrol_year"})

    share_latest = _latest(share, min_year)

    df = (
        lays_latest[["Entity", "Code", "lays_year", "Learning-Adjusted Years of School"]]
        .merge(gap_latest[["Code", "enrol_year", "pri_net", "sec_net", "pri_to_sec_drop", "sec_gender_gap"]], on="Code", how="inner")
        .merge(oos_latest[["Code", "oos_year", "total_oos", "female_oos_pct"]], on="Code", how="left")
        .merge(share_latest[["Code", "Share of population with no formal education, 1820-2020"]], on="Code", how="left")
        .rename(columns={
            "Entity": "country",
            "Learning-Adjusted Years of School": "lays",
            "Share of population with no formal education, 1820-2020": "no_edu_pct",
        })
    )

    # Climate (ND-GAIN Country Index, University of Notre Dame): latest year per country.
    # Vulnerability 0-1, higher = more exposed and sensitive; readiness 0-1, higher = better able to adapt.
    for path, col in ((vuln_path, "climate_vuln"), (ready_path, "climate_ready")):
        nd = pd.read_csv(path)
        years = [c for c in nd.columns if c.isdigit()]
        latest = nd.set_index("ISO3")[years].apply(lambda r: r.dropna().iloc[-1] if r.notna().any() else np.nan, axis=1)
        df[col] = df["Code"].map(latest)

    df["total_oos_filled"] = df["total_oos"].fillna(df["total_oos"].median())
    df["no_edu_filled"] = df["no_edu_pct"].fillna(df["no_edu_pct"].median())

    # Composite risk: 40% drop-off, 40% learning deficit, 20% out-of-school volume (log)
    s = MinMaxScaler()
    norm_drop = s.fit_transform(df[["pri_to_sec_drop"]].clip(lower=0)).ravel()
    norm_lays_gap = 1 - s.fit_transform(df[["lays"]]).ravel()
    norm_oos = s.fit_transform(np.log1p(df[["total_oos_filled"]])).ravel()
    df["risk_score"] = ((0.4 * norm_drop + 0.4 * norm_lays_gap + 0.2 * norm_oos) * 100).round(1)

    model = RandomForestRegressor(n_estimators=300, random_state=42)
    kf = KFold(n_splits=5, shuffle=True, random_state=42)
    oof = cross_val_predict(model, df[FEATURES], df["lays"], cv=kf)  # each prediction from a model that never saw that country
    df["predicted_lays"] = oof.round(2)
    ss_res = ((df["lays"] - oof) ** 2).sum()
    ss_tot = ((df["lays"] - df["lays"].mean()) ** 2).sum()
    model.fit(df[FEATURES], df["lays"])

    slope = LinearRegression().fit(df[["sec_net"]], df["lays"]).coef_[0]
    has_c = df["climate_vuln"].notna()
    q75 = df.loc[has_c, "climate_vuln"].quantile(0.75)
    top10 = df.sort_values("risk_score", ascending=False).head(10)
    metrics = {
        "n_countries": int(len(df)),
        "cv_r2": round(float(1 - ss_res / ss_tot), 3),
        "cv_mae_years": round(float(np.abs(df["lays"] - oof).mean()), 2),
        "feature_importance": {f: round(float(v), 3) for f, v in zip(FEATURES, model.feature_importances_)},
        "r_drop_vs_lays": round(float(df["pri_to_sec_drop"].corr(df["lays"])), 2),
        "lays_per_sec_point": round(float(slope), 3),
        "climate_countries": int(has_c.sum()),
        "climate_q75": round(float(q75), 3),
        "top10_in_climate_top_quartile": int((top10["climate_vuln"] >= q75).sum()),
        "r_risk_vs_climate": round(float(df.loc[has_c, "risk_score"].corr(df.loc[has_c, "climate_vuln"])), 2),
    }
    return df.sort_values("risk_score", ascending=False).reset_index(drop=True), model, metrics


def to_records(df):
    out = []
    for _, r in df.iterrows():
        est = bool(pd.isna(r["total_oos"]))
        out.append({
            "country": r["country"], "code": r["Code"],
            "lays": round(float(r["lays"]), 2), "pred_lays": float(r["predicted_lays"]),
            "pri_net": round(float(r["pri_net"]), 1), "sec_net": round(float(r["sec_net"]), 1),
            "drop_off": round(float(r["pri_to_sec_drop"]), 1),
            "gender_gap": round(float(r["sec_gender_gap"]), 1),
            "oos": int(r["total_oos_filled"]), "oos_is_est": est,
            "female_oos_pct": None if est or pd.isna(r["female_oos_pct"]) else round(float(r["female_oos_pct"]), 1),
            "enrol_year": int(r["enrol_year"]), "oos_year": None if est else int(r["oos_year"]),
            "risk_score": float(r["risk_score"]),
            "climate_vuln": None if pd.isna(r["climate_vuln"]) else round(float(r["climate_vuln"]), 3),
            "climate_ready": None if pd.isna(r["climate_ready"]) else round(float(r["climate_ready"]), 3),
        })
    return out


if __name__ == "__main__":
    results, _, metrics = load_and_model()  # _ is the trained model
    print(json.dumps(metrics, indent=2))
    print(results[["country", "lays", "predicted_lays", "pri_to_sec_drop", "risk_score"]].head(10).to_string(index=False))
    with open("eduscope_data.json", "w", encoding="utf-8") as f:
        json.dump({"metrics": metrics, "countries": to_records(results)}, f)

    import joblib
    model = _
    joblib.dump({"model": model, "features": FEATURES, "metrics": metrics}, "eduscope_model.joblib")

    cols = ["country", "Code", "risk_score", "lays", "predicted_lays", "pri_net", "sec_net", "pri_to_sec_drop",
            "sec_gender_gap", "total_oos", "female_oos_pct", "no_edu_pct", "climate_vuln", "climate_ready",
            "enrol_year", "lays_year", "oos_year"]
    results[cols].round(2).to_csv("eduscope_processed.csv", index=False)
    print("Wrote eduscope_data.json, eduscope_model.joblib, eduscope_processed.csv")
