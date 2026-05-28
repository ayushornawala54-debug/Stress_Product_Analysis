import streamlit as st
import pandas as pd
import joblib
import matplotlib.pyplot as plt


st.set_page_config(page_title="Model Comparison", layout="wide")
st.title("⚖️ Model Comparison – Productivity Prediction")


lr_model = joblib.load("models/linear_model.pkl")
dt_model = joblib.load("models/decision_tree_model.pkl")
rf_model = joblib.load("models/productivity_model.pkl")
model_columns = joblib.load("models/model_columns.pkl")


st.sidebar.header("Enter Student Details")

age = st.sidebar.slider("Age", 17, 35, 22)
sleep_hours = st.sidebar.slider("Sleep Hours", 3, 10, 7)
study_hours = st.sidebar.slider("Study Hours", 0, 12, 4)
screen_time = st.sidebar.slider("Screen Time", 0, 12, 5)
physical_activity = st.sidebar.slider("Physical Activity", 0, 15, 3)
attendance = st.sidebar.slider("Attendance %", 50, 100, 80)
mental_fatigue = st.sidebar.slider("Mental Fatigue", 1, 10, 5)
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


if st.button("🔮 Compare Models"):

    lr_pred = lr_model.predict(input_df)[0]
    dt_pred = dt_model.predict(input_df)[0]
    rf_pred = rf_model.predict(input_df)[0]

    st.subheader("📊 Model Predictions")

    col1, col2, col3 = st.columns(3)
    col1.metric("Linear Regression", f"{lr_pred:.2f}")
    col2.metric("Decision Tree", f"{dt_pred:.2f}")
    col3.metric("Random Forest", f"{rf_pred:.2f}")

    
    predictions = {
        "Linear Regression": lr_pred,
        "Decision Tree": dt_pred,
        "Random Forest": rf_pred
    }

    best_model = max(predictions, key=predictions.get)

    st.success(f"🏆 Best Model Based on Prediction: **{best_model}**")

    
    st.subheader("📈 Prediction Comparison")

    fig, ax = plt.subplots()
    ax.bar(predictions.keys(), predictions.values())
    ax.set_ylabel("Productivity Score")
    ax.set_title("Model Comparison")

    st.pyplot(fig)


st.subheader("📊 Model Performance Summary")

metrics_df = pd.DataFrame({
    "Model": ["Linear Regression", "Decision Tree", "Random Forest"],
    "MAE": [1.55, 0.147, 0.197],
    "RMSE": [1.93, 1.09, 0.91],
    "R² Score": [0.9802, 0.9936, 0.9955]
})

st.dataframe(metrics_df)