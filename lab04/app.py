import joblib
import pandas as pd
import streamlit as st

st.title("Titanic Survival Prediction")
st.image("./titanic.jpg")

pipe = joblib.load("../models/titanic_pipeline.joblib")

# get inputs
with st.sidebar:
    st.markdown("Please provide the passenger information:")
    sex = st.selectbox("Sex", ["female", "male"])
    age = int(st.number_input("Age:", 0, 120, 20))
    sibsp = int(st.number_input("No. of siblings / spouses aboard:", 0, 10, 0))
    parch = int(st.number_input("No. of parents / children aboard:", 0, 10, 0))
    pclass = st.selectbox("Ticket class (1 = 1st, 2 = 2nd, 3 = 3rd)", [1, 2, 3])
    fare = int(st.number_input("Fare", 0, 100, 0))
    btn = st.button("Predict")

passenger = pd.DataFrame(
    {
        "pclass": [pclass],
        "sex": [sex],
        "age": [age],
        "sibsp": [sibsp],
        "parch": [parch],
        "fare": [fare],
    }
)

if btn:
    y_pred = pipe.predict_proba(passenger)
    st.metric("Survival probability", f"{y_pred[0,1]*100:.2f}%")
