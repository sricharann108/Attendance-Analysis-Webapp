"""Attendance Analysis Web App
Statistics topics used: descriptive statistics, z-score, Pearson correlation,
and simple linear regression (least squares) to predict marks from attendance.
"""
import numpy as np
import pandas as pd
from flask import Flask, jsonify, render_template, request

app = Flask(__name__)
DEFAULT_CSV = "data/attendance.csv"
THRESHOLD = 75  # minimum attendance %


def analyze(df):
    df = df.dropna(subset=["name", "attendance", "marks"]).copy()
    att = df["attendance"].astype(float)
    marks = df["marks"].astype(float)

    # 1. Descriptive statistics
    mean, std = att.mean(), att.std(ddof=1)
    stats = {
        "count": int(len(df)),
        "mean": round(mean, 2),
        "median": round(att.median(), 2),
        "std": round(std, 2),
        "min": float(att.min()),
        "max": float(att.max()),
    }

    # 2. Z-score -> flag students unusually low or below threshold
    df["z_score"] = ((att - mean) / std).round(2)
    df["at_risk"] = (df["z_score"] < -1) | (att < THRESHOLD)

    # 3. Pearson correlation
    r = float(np.corrcoef(att, marks)[0, 1])

    # 4. Simple linear regression: marks = slope * attendance + intercept
    slope, intercept = np.polyfit(att, marks, 1)
    predicted = slope * att + intercept
    ss_res = ((marks - predicted) ** 2).sum()
    ss_tot = ((marks - marks.mean()) ** 2).sum()
    r2 = float(1 - ss_res / ss_tot)

    students = [
        {
            "name": str(row["name"]),
            "attendance": float(row["attendance"]),
            "marks": float(row["marks"]),
            "z_score": float(row["z_score"]),
            "at_risk": bool(row["at_risk"]),
        }
        for _, row in df.iterrows()
    ]
    return {
        "stats": stats,
        "correlation": round(r, 3),
        "regression": {
            "slope": round(float(slope), 3),
            "intercept": round(float(intercept), 3),
            "r2": round(r2, 3),
        },
        "students": students,
    }


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/analysis", methods=["GET", "POST"])
def api_analysis():
    try:
        if request.method == "POST":
            df = pd.read_csv(request.files["file"])
        else:
            df = pd.read_csv(DEFAULT_CSV)
        df.columns = [c.strip().lower() for c in df.columns]
        if not {"name", "attendance", "marks"}.issubset(df.columns):
            return jsonify(error="CSV needs columns: name, attendance, marks"), 400
        return jsonify(analyze(df))
    except Exception as e:
        return jsonify(error=str(e)), 400


if __name__ == "__main__":
    app.run(debug=True)
