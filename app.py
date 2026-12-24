from pathlib import Path
import joblib
import pandas as pd
import streamlit as st

model = joblib.load(Path(__file__).parent / "model.joblib")
HOURS = {"Less than 2 hours": 1, "2 to 5 hours": 2, "5 to 10 hours": 3, "More than 10 hours": 4}

st.title("Student Performance Predictor")
with st.form("student"):
    absences = st.number_input("Classes missed (absences)", 0, 93, 4)
    hours = st.selectbox("Study hours per week", list(HOURS), index=1)
    g1 = st.number_input("First period marks (0-20)", 0, 20, 10)
    g2 = st.number_input("Second period marks (0-20)", 0, 20, 10)
    submitted = st.form_submit_button("Predict result")

if submitted:
    row = pd.DataFrame([[absences, HOURS[hours], g1, g2]], columns=model["features"])
    marks = min(max(model["reg"].predict(row)[0], 0), 20)
    chance = model["clf"].predict_proba(row)[0, 1]
    st.metric("Predicted final marks", f"{marks:.1f} / 20")
    if chance >= 0.5:
        st.success(f"Likely to pass ({chance:.0%} probability)")
    else:
        st.error(f"At risk of failing ({chance:.0%} probability of passing)")
