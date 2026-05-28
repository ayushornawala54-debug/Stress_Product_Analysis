# -----------------------------
# IMPORT LIBRARIES
# -----------------------------
import streamlit as st
import pandas as pd
import joblib
import matplotlib.pyplot as plt
import seaborn as sns
import os

# -----------------------------
# PAGE CONFIG
# -----------------------------
st.set_page_config(page_title="Student Productivity Dashboard", layout="wide")

# -----------------------------
# LOAD MODEL (ERROR-PROOF)
# -----------------------------
# Absolute path to the models folder
model_path = os.path.join(os.getcwd(), "models", "productivity_model.pkl")

try:
    model = joblib.load(model_path)
    st.success("Model loaded successfully!")
except FileNotFoundError:
    st.error(f"Model not found at {model_path}. Please check the path.")
    st.stop()  # Stop execution if model not found

# -----------------------------
# DASHBOARD TITLE
# -----------------------------
st.title("Student Productivity Analysis & Prediction")
st.markdown(
    "This dashboard predicts a student's productivity score based on lifestyle, academic habits, and stress levels."
)

# -----------------------------
# USER INPUT
# -----------------------------
st.header("Enter Student Data")

age = st.number_input("Age", min_value=15, max_value=35, value=20)
gender = st.selectbox("Gender", ["Male", "Female"])
course = st.selectbox("Course", ["BSc", "BCom", "BTech", "MSc", "MBA"])
sleep_hours = st.number_input("Sleep Hours per Day", 0, 12, 7)
study_hours = st.number_input("Study Hours per Day", 0, 12, 3)
screen_time = st.number_input("Screen Time (hours/day)", 0, 12, 4)
physical_activity = st.number_input("Physical Activity (hours/week)", 0, 20, 2)
attendance_percentage = st.number_input("Attendance (%)", 0, 100, 80)
stress_level = st.selectbox("Stress Level", ["Low", "Medium", "High"])
mental_fatigue = st.number_input("Mental Fatigue (1-10)", 0, 10, 5)
caffeine_intake = st.number_input("Caffeine Intake (cups/day)", 0, 10, 1)
social_interaction = st.number_input("Social Interaction (hours/week)", 0, 20, 5)

# -----------------------------
# ENCODE CATEGORICAL VARIABLES
# -----------------------------
gender_val = 1 if gender == "Male" else 0
course_dict = {"BSc": 0, "BCom": 1, "BTech": 2, "MSc": 3, "MBA": 4}
course_val = course_dict[course]
stress_dict = {"Low": 0, "Medium": 1, "High": 2}
stress_val = stress_dict[stress_level]

input_data = pd.DataFrame({
    "age": [age],
    "gender": [gender_val],
    "course": [course_val],
    "sleep_hours": [sleep_hours],
    "study_hours": [study_hours],
    "screen_time": [screen_time],
    "physical_activity": [physical_activity],
    "attendance_percentage": [attendance_percentage],
    "stress_level": [stress_val],
    "mental_fatigue": [mental_fatigue],
    "caffeine_intake": [caffeine_intake],
    "social_interaction": [social_interaction]
})

# -----------------------------
# PREDICTION
# -----------------------------
if st.button("Predict Productivity Score"):
    try:
        pred = model.predict(input_data)[0]
        st.success(f"Predicted Productivity Score: {pred:.2f}")
        
        # Performance Level
        if pred < 40:
            level = "Low"
        elif pred < 70:
            level = "Medium"
        else:
            level = "High"
        st.info(f"Performance Level: {level}")
    except Exception as e:
        st.error(f"Prediction failed: {e}")

# -----------------------------
# FEATURE IMPORTANCE
# -----------------------------
st.header("Feature Importance")

try:
    feat_importance = pd.Series(
        model.feature_importances_,
        index=input_data.columns
    ).sort_values(ascending=False)

    plt.figure(figsize=(8,5))
    sns.barplot(x=feat_importance.values, y=feat_importance.index)
    plt.title("Feature Importance - Random Forest Model")
    st.pyplot(plt)
except Exception as e:
    st.warning(f"Feature importance plot failed: {e}")
