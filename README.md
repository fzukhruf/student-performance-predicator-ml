# Student Performance Predictor
Predicts a student's final math marks (0-20) and pass/fail from absences, weekly study time and two previous marks.

## Run (Python 3.12 or newer)
    pip install -r requirements.txt
    streamlit run app.py

To retrain, run all cells in `notebook.ipynb`; it rewrites `model.joblib`.

## Dataset
UCI Student Performance, `student-mat.csv` (395 students), P. Cortez and A. Silva, 2008.
Source: https://archive.ics.uci.edu/dataset/320/student+performance
Copy downloaded from https://github.com/guipsamora/pandas_exercises (04_Apply/Students_Alcohol_Consumption).

Attendance is represented by `absences`; study time is recorded in four bands, not exact hours.

## Results (test set, 79 students)
| Metric | Value |
|---|---|
| MAE | 1.33 |
| RMSE | 2.02 |
| R² | 0.80 |
| Pass/fail accuracy | 88.6% (majority baseline 67.1%) |

Confusion matrix (rows actual, columns predicted; Fail, Pass): [[23, 3], [6, 47]]
