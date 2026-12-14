"""Pandas cleaning, summaries, and statistics for Student Performance Analyzer."""
from pathlib import Path
import json
import numpy as np
import pandas as pd

SUBJECTS = ["Math", "Python", "Statistics", "DBMS", "English"]
NUMERIC = ["Attendance_Pct", "Study_Hours_Per_Week", *SUBJECTS]

def load_data(data_dir="."):
    """Load CSV files, treating empty cells as missing while preserving literal 'None'."""
    data_dir = Path(data_dir)
    try:
        students = pd.read_csv(data_dir / "student_performance.csv", keep_default_na=False)
        departments = pd.read_csv(data_dir / "department_info.csv", keep_default_na=False)
    except FileNotFoundError as exc:
        raise FileNotFoundError(f"Required project CSV not found: {exc.filename}") from exc
    for col in students.columns:
        if col != "Student_ID":
            students[col] = students[col].replace(r"^\s*$", np.nan, regex=True)
    for col in departments.columns:
        departments[col] = departments[col].replace(r"^\s*$", np.nan, regex=True)
    return students, departments

def clean_data(raw):
    """Drop duplicates, normalize categories, impute gaps, cap IQR outliers, add analysis fields."""
    df = raw.copy()
    before = {"rows": int(len(df)), "duplicate_rows": int(df.duplicated().sum()),
              "missing": {k:int(v) for k,v in df.isna().sum().items()}}
    df = df.drop_duplicates().copy()
    for col in ["Gender", "Department", "Section", "Internet_Access", "Parental_Education", "Extracurricular"]:
        df[col] = df[col].astype("string").str.strip()
    df["Gender"] = df["Gender"].str.lower().map({"male":"Male", "female":"Female"})
    df["Exam_Date"] = pd.to_datetime(df["Exam_Date"], format="%d-%m-%Y", errors="coerce")
    for col in NUMERIC:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    for col in NUMERIC:
        df[col] = df[col].fillna(df[col].median())
    # Empty/invalid categories use the most frequent known category; literal 'None' remains a value.
    for col in ["Gender", "Parental_Education"]:
        df[col] = df[col].fillna(df[col].mode().iloc[0])
    # Study hours cannot be negative; IQR caps retain rows while reducing extreme influence.
    df["Study_Hours_Per_Week"] = df["Study_Hours_Per_Week"].clip(lower=0)
    for col in ["Study_Hours_Per_Week", "Statistics"]:
        q1, q3 = df[col].quantile([.25,.75]); iqr = q3-q1
        df[col] = df[col].clip(q1-1.5*iqr, q3+1.5*iqr)
    df["Total"] = df[SUBJECTS].sum(axis=1)
    df["Average"] = df[SUBJECTS].mean(axis=1).round(2)
    df["Grade"] = pd.cut(df["Average"], bins=[-np.inf,39.999,49.999,59.999,69.999,89.999,np.inf],
                         labels=["F","D","C","B","A","A+"]).astype("string")
    df["Result"] = np.where(df["Average"] >= 40, "Pass", "Fail")
    before["rows_after_deduplication"] = int(len(df))
    before["missing_after_cleaning"] = {k:int(v) for k,v in df.isna().sum().items()}
    return df, before

def make_summary(df, audit):
    grouped = df.groupby("Department", observed=True)["Average"].agg(["mean","count"]).round(2)
    subj = df[SUBJECTS].mean().round(2)
    corr = df[["Study_Hours_Per_Week","Attendance_Pct","Average"]].corr().round(3)
    cov = df[["Study_Hours_Per_Week","Attendance_Pct","Average"]].cov().round(3)
    stats = {}
    for col in ["Average", *SUBJECTS, "Attendance_Pct", "Study_Hours_Per_Week"]:
        x=df[col]
        stats[col]={"mean":round(float(x.mean()),2),"median":round(float(x.median()),2),
                    "mode":round(float(x.mode().iloc[0]),2),"variance":round(float(x.var()),2),
                    "std":round(float(x.std()),2),"percentiles":{str(p):round(float(x.quantile(p/100)),2) for p in [25,50,75,90]}}
    low=df[(df.Average<40)|(df.Attendance_Pct<65)]
    internet=df.groupby("Internet_Access",observed=True).Average.mean().round(2).to_dict()
    return {"audit":audit,"rows_cleaned":int(len(df)),"columns_cleaned":int(df.shape[1]),
        "outlier_policy":"Study hours clipped at zero then IQR bounds; Statistics clipped to IQR bounds; rows retained.",
        "grade_distribution":{str(k):int(v) for k,v in df.Grade.value_counts().items()},
        "result_distribution":{str(k):int(v) for k,v in df.Result.value_counts().items()},
        "department_average":{str(k):float(v) for k,v in grouped["mean"].items()},
        "department_count":{str(k):int(v) for k,v in grouped["count"].items()},
        "subject_average":{str(k):float(v) for k,v in subj.items()},
        "correlation":corr.to_dict(),"covariance":cov.to_dict(),"descriptive_statistics":stats,
        "internet_average":{str(k):float(v) for k,v in internet.items()},
        "at_risk_count":int(len(low)),"at_risk_percent":round(float(100*len(low)/len(df)),1),
        "top_10":df.nlargest(10,"Average")[["Student_ID","Name","Department","Average","Grade"]].to_dict("records")}

def export_data(df, summary, output_dir="."):
    output_dir=Path(output_dir); output_dir.mkdir(parents=True,exist_ok=True)
    df.to_csv(output_dir/"cleaned_students.csv",index=False,date_format="%Y-%m-%d")
    (output_dir/"summary.json").write_text(json.dumps(summary,indent=2,default=str),encoding="utf-8")
