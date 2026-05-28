import streamlit as st
import pandas as pd
import joblib

st.set_page_config(page_title="AI Recommendations", layout="centered")

st.title("🧠 AI Smart Recommendations")
st.write("Get personalized suggestions to improve productivity")


model = joblib.load("models/productivity_model.pkl")
model_columns = joblib.load("models/model_columns.pkl")


age = st.slider("Age", 17, 35, 22)
sleep = st.slider("Sleep Hours", 3, 10, 6)
study = st.slider("Study Hours", 0, 12, 4)
screen = st.slider("Screen Time", 0, 12, 6)
activity = st.slider("Physical Activity", 0, 15, 2)
attendance = st.slider("Attendance %", 50, 100, 75)
fatigue = st.slider("Mental Fatigue", 1, 10, 6)
caffeine = st.slider("Caffeine Intake", 0, 6, 2)
social = st.slider("Social Interaction", 0, 15, 4)

gender = st.selectbox("Gender", ["Male", "Female"])
course = st.selectbox("Course", ["BSc", "BTech", "MCA", "MSc", "MTech"])
stress = st.selectbox("Stress Level", ["Low", "Medium", "High"])


input_df = pd.DataFrame(columns=model_columns)

input_df.loc[0, "age"] = age
input_df.loc[0, "sleep_hours"] = sleep
input_df.loc[0, "study_hours"] = study
input_df.loc[0, "screen_time"] = screen
input_df.loc[0, "physical_activity"] = activity
input_df.loc[0, "attendance_percentage"] = attendance
input_df.loc[0, "mental_fatigue"] = fatigue
input_df.loc[0, "caffeine_intake"] = caffeine
input_df.loc[0, "social_interaction"] = social


if f"gender_{gender}" in model_columns:
    input_df.loc[0, f"gender_{gender}"] = 1

if f"course_{course}" in model_columns:
    input_df.loc[0, f"course_{course}"] = 1

if stress == "Low":
    if "stress_level_Low" in model_columns:
        input_df.loc[0, "stress_level_Low"] = 1
elif stress == "Medium":
    if "stress_level_Medium" in model_columns:
        input_df.loc[0, "stress_level_Medium"] = 1

input_df = input_df.fillna(0)


if st.button("🔍 Analyze & Suggest"):

    prediction = model.predict(input_df)[0]

    st.subheader(f"📊 Predicted Score: {prediction:.2f}")

    st.subheader("💡 Smart Suggestions")

    
    if sleep < 6:
        st.warning("😴 Increase sleep hours for better focus")

    if screen > 6:
        st.warning("📱 Reduce screen time to improve productivity")

    if activity < 3:
        st.warning("🏃 Increase physical activity")

    if fatigue > 6:
        st.warning("🧠 Reduce mental fatigue (take breaks)")

    if attendance < 75:
        st.warning("🏫 Improve attendance")

    if stress == "High":
        st.error("🚨 High stress detected – try meditation or relaxation")

    if prediction > 75:
        st.success("🔥 You are already performing very well!")

    if prediction < 40:
        st.error("⚠️ Immediate improvement needed!")