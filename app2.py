import streamlit as st
import pandas as pd
import joblib
import matplotlib.pyplot as plt
import seaborn as sns


st.set_page_config(page_title="Productivity Prediction", layout="wide")


model = joblib.load("models/productivity_model.pkl")
model_columns = joblib.load("models/model_columns.pkl")


st.title("🎓 Student Stress & Productivity Analysis")
st.markdown("Predict student productivity using academic, lifestyle, and stress factors.")


st.sidebar.header("Enter Student Details")

age = st.sidebar.slider("Age", 17, 35, 22)
sleep_hours = st.sidebar.slider("Sleep Hours", 3, 10, 7)
study_hours = st.sidebar.slider("Study Hours", 0, 12, 4)
screen_time = st.sidebar.slider("Screen Time (hrs/day)", 0, 12, 5)
physical_activity = st.sidebar.slider("Physical Activity (hrs/week)", 0, 15, 3)
attendance = st.sidebar.slider("Attendance %", 50, 100, 80)
mental_fatigue = st.sidebar.slider("Mental Fatigue (1–10)", 1, 10, 5)
caffeine = st.sidebar.slider("Caffeine Intake", 0, 6, 1)
social = st.sidebar.slider("Social Interaction", 0, 15, 5)

gender = st.sidebar.selectbox("Gender", ["Male", "Female"])
course = st.sidebar.selectbox("Course", ["BSc", "BTech", "MCA", "MSc", "MTech"])
stress = st.sidebar.selectbox("Stress Level", ["Low", "Medium", "High"])


input_df = pd.DataFrame(columns=model_columns)


input_df.loc[0, "age"] = age
input_df.loc[0, "sleep_hours"] = sleep_hours
input_df.loc[0, "study_hours"] = study_hours
input_df.loc[0, "screen_time"] = screen_time
input_df.loc[0, "physical_activity"] = physical_activity
input_df.loc[0, "attendance_percentage"] = attendance
input_df.loc[0, "mental_fatigue"] = mental_fatigue
input_df.loc[0, "caffeine_intake"] = caffeine
input_df.loc[0, "social_interaction"] = social



gender_col = f"gender_{gender}"
if gender_col in model_columns:
    input_df.loc[0, gender_col] = 1


course_col = f"course_{course}"
if course_col in model_columns:
    input_df.loc[0, course_col] = 1


if stress == "Low":
    if "stress_level_Low" in model_columns:
        input_df.loc[0, "stress_level_Low"] = 1
elif stress == "Medium":
    if "stress_level_Medium" in model_columns:
        input_df.loc[0, "stress_level_Medium"] = 1



input_df = input_df.fillna(0)


if st.button("🔮 Predict Productivity"):

    prediction = model.predict(input_df)[0]

    st.subheader("📊 Prediction Result")
    st.success(f"Predicted Productivity Score: **{prediction:.2f}**")

   
    if prediction < 40:
        st.error("Low Productivity 🚨")
    elif prediction < 70:
        st.warning("Moderate Productivity ⚠️")
    else:
        st.success("High Productivity ✅")


st.subheader("📈 Factors Affecting Productivity")

importance = pd.Series(
    model.feature_importances_,
    index=model_columns
).sort_values(ascending=False)[:10]

fig, ax = plt.subplots()
sns.barplot(x=importance.values, y=importance.index, ax=ax)
ax.set_title("Top Factors Affecting Productivity")

st.pyplot(fig)