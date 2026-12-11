"""Analysis of factors affecting student exam performance.

Usage (from the project root):
    python src/analysis.py                  # uses data/student_performance.csv
    python src/analysis.py path/to/file.csv # uses another CSV with the same columns
"""
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_DATA = ROOT / "data" / "student_performance.csv"
CHART_DIR = ROOT / "outputs" / "charts"
REQUIRED = ["gender", "study_hours", "attendance", "sleep_hours", "parent_education", "exam_score"]


def load(path: Path) -> pd.DataFrame:
    if not path.exists():
        sys.path.insert(0, str(ROOT / "src"))
        from generate_data import generate
        print("Dataset not found; generating synthetic data.")
        path.parent.mkdir(parents=True, exist_ok=True)
        generate().to_csv(path, index=False)
    df = pd.read_csv(path)
    missing_cols = [c for c in REQUIRED if c not in df.columns]
    if missing_cols:
        raise ValueError(f"Missing required columns: {missing_cols}")
    return df


def clean(df: pd.DataFrame) -> tuple[pd.DataFrame, dict]:
    report = {"rows_raw": len(df), "duplicates": int(df.duplicated().sum()),
              "missing_values": int(df.isna().sum().sum())}
    df = df.drop_duplicates().dropna(subset=REQUIRED).copy()
    report["rows_clean"] = len(df)
    return df, report


def analyze(df: pd.DataFrame) -> dict:
    numeric = ["study_hours", "attendance", "sleep_hours"]
    df = df.copy()
    df["study_band"] = pd.cut(df["study_hours"], [-0.1, 10, 20, 1e9],
                              labels=["Low (0-10h)", "Medium (10-20h)", "High (20h+)"])
    return {
        "summary": df[numeric + ["exam_score"]].describe().round(2),
        "correlation": df[numeric + ["exam_score"]].corr()["exam_score"].drop("exam_score").round(3),
        "by_gender": df.groupby("gender")["exam_score"].agg(["mean", "std", "count"]).round(2),
        "by_parent_education": df.groupby("parent_education")["exam_score"].agg(["mean", "count"]).round(2),
        "by_study_band": df.groupby("study_band", observed=True)["exam_score"].mean().round(2),
        "df": df,
    }


def charts(res: dict) -> None:
    CHART_DIR.mkdir(parents=True, exist_ok=True)
    df = res["df"]
    color = "#2E75B6"

    fig, ax = plt.subplots(figsize=(6, 3.6))
    ax.hist(df["exam_score"], bins=25, color=color, edgecolor="white")
    ax.set(title="Distribution of Exam Scores", xlabel="Exam score", ylabel="Students")
    fig.tight_layout(); fig.savefig(CHART_DIR / "fig1_score_distribution.png", dpi=150); plt.close(fig)

    fig, ax = plt.subplots(figsize=(6, 3.6))
    res["by_study_band"].plot(kind="bar", color=color, ax=ax, rot=0)
    ax.set(title="Average Exam Score by Study Hours", xlabel="", ylabel="Average score")
    fig.tight_layout(); fig.savefig(CHART_DIR / "fig2_score_by_study_hours.png", dpi=150); plt.close(fig)

    fig, ax = plt.subplots(figsize=(6, 3.6))
    ax.scatter(df["attendance"], df["exam_score"], s=8, alpha=0.5, color=color)
    ax.set(title="Attendance vs. Exam Score", xlabel="Attendance (%)", ylabel="Exam score")
    fig.tight_layout(); fig.savefig(CHART_DIR / "fig3_attendance_vs_score.png", dpi=150); plt.close(fig)

    fig, ax = plt.subplots(figsize=(6, 3.6))
    res["correlation"].plot(kind="barh", color=color, ax=ax)
    ax.set(title="Correlation with Exam Score", xlabel="Pearson r")
    fig.tight_layout(); fig.savefig(CHART_DIR / "fig4_correlations.png", dpi=150); plt.close(fig)


def main(path: Path) -> None:
    raw = load(path)
    df, report = clean(raw)
    res = analyze(df)
    charts(res)

    print("=== Data cleaning ===")
    for k, v in report.items():
        print(f"{k}: {v}")
    print("\n=== Summary statistics ===")
    print(res["summary"])
    print("\n=== Correlation with exam score ===")
    print(res["correlation"])
    print("\n=== Average score by gender ===")
    print(res["by_gender"])
    print("\n=== Average score by parental education ===")
    print(res["by_parent_education"])
    print("\n=== Average score by study hours ===")
    print(res["by_study_band"])
    print(f"\nCharts saved to {CHART_DIR}")


if __name__ == "__main__":
    main(Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_DATA)
