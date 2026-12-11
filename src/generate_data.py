"""Generate a synthetic student performance dataset (1,000 rows) for practice.

Replace data/student_performance.csv with a real dataset if your course requires one.
"""
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "data" / "student_performance.csv"


def generate(n: int = 1000, seed: int = 42) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    df = pd.DataFrame({
        "gender": rng.choice(["Female", "Male"], n),
        "study_hours": rng.normal(15, 6, n).clip(0, 40).round(1),
        "attendance": rng.normal(82, 10, n).clip(40, 100).round(1),
        "sleep_hours": rng.normal(7, 1.2, n).clip(3, 11).round(1),
        "parent_education": rng.choice(["High School", "Bachelor", "Master or above"], n, p=[0.4, 0.4, 0.2]),
    })
    edu = df["parent_education"].map({"High School": -2, "Bachelor": 1, "Master or above": 3})
    df["exam_score"] = (35 + 1.1 * df["study_hours"] + 0.25 * df["attendance"]
                        + 1.5 * df["sleep_hours"].clip(upper=8) + edu
                        + rng.normal(0, 6, n)).clip(0, 100).round(1)
    return df


if __name__ == "__main__":
    OUT.parent.mkdir(parents=True, exist_ok=True)
    generate().to_csv(OUT, index=False)
    print(f"Saved {OUT}")
