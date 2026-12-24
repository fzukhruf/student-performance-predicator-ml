# Short report: Student Performance Predictor

**Goal.** Predict the final result from attendance, study time and previous marks.

**Method.** Checked types, duplicates and missing values (none found in the used columns). 80/20 split, stratified on pass/fail. Imputer and scaler fitted on training data only. Linear Regression for marks, Logistic Regression for pass/fail.

**Results.** MAE 1.33, RMSE 2.02, R² 0.80; accuracy 88.6% against a 67.1% baseline.

**Main factor.** The second period mark (G2) has by far the largest effect, then G1. Absences and study time add little once previous marks are known. Their small negative coefficients are associations, not proof that studying lowers results.

**Limitations.** Small dataset from two Portuguese schools. 38 students have a final mark of 0, which is hard to predict. The model needs G2, so it cannot warn early in the year.
