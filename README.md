# Analysis of Factors Affecting Student Exam Performance

A data analysis mini project that examines how study hours, attendance, sleep, parental education, and gender relate to student exam scores.

## Project structure

```
.
├── data/               # dataset (CSV)
├── docs/               # synopsis, report, and presentation (add yours here)
├── outputs/charts/     # generated charts
├── src/
│   ├── analysis.py     # cleaning, statistics, correlations, charts
│   └── generate_data.py# creates a synthetic dataset if none is provided
├── requirements.txt
└── README.md
```

## Setup

```bash
git clone <your-repo-url>
cd student-exam-performance-analysis
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Run

```bash
python src/generate_data.py      # optional: create the synthetic dataset
python src/analysis.py           # run the full analysis
python src/analysis.py path/to/other.csv   # or use your own CSV
```

The script prints cleaning results, summary statistics, correlations, and group averages, and saves four charts to `outputs/charts/`.

## Required columns

`gender`, `study_hours`, `attendance`, `sleep_hours`, `parent_education`, `exam_score`

## Key findings (synthetic dataset, seed 42)

- Study hours have the strongest correlation with exam score (r ≈ 0.67).
- Attendance shows a weaker positive link (r ≈ 0.19); sleep shows a small one (r ≈ 0.14).
- Average scores rise from about 73 (0–10 study hours) to about 91 (20+ hours).
- Gender shows almost no difference.

## Data note

The included dataset is synthetic. Replace `data/student_performance.csv` with real data before drawing conclusions about real students.

## Limitations

The analysis shows association, not causation.
