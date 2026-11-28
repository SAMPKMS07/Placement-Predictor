import pandas as pd
import streamlit as st
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split

st.title("Student Placement Predictor")

df = pd.read_csv("data.csv")
X = df[["CGPA","Skills","Internships"]]
y = df["Placed"]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)
st.write(f"Model Accuracy: {model.score(X_test, y_test)*100:.1f}%")

st.header("Check Your Placement Chance")
cgpa = st.slider("CGPA", 5.0, 10.0, 7.5)
skills = st.slider("Skills (1-10)", 1, 10, 5)
internships = st.slider("Internships", 0, 3, 1)

if st.button("Predict"):
    pred = model.predict([[cgpa, skills, internships]])[0]
    prob = model.predict_proba([[cgpa, skills, internships]])[0][1]*100
    if pred == 1:
        st.success(f"Placed! Chance: {prob:.1f}%")
    else:
        st.error(f"Not Placed. Chance: {prob:.1f}% - Improve Skills + Internships")
