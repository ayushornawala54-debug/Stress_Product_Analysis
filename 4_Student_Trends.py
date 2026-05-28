import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Student Trends", layout="wide")

st.title("📈 Student-wise Trend Analysis")
st.write("Analyze daily trends of individual students")


df = pd.read_csv("data/student_data_large.csv")


student_ids = df["student_id"].unique()
selected_student = st.selectbox("Select Student ID", student_ids)

student_df = df[df["student_id"] == selected_student]

st.subheader(f"Student ID: {selected_student} | Total Records: {len(student_df)}")


st.markdown("### 📊 Productivity Over Time")
st.line_chart(student_df["productivity_score"])

col1, col2 = st.columns(2)

with col1:
    st.markdown("### 😴 Sleep Hours Trend")
    st.line_chart(student_df["sleep_hours"])

with col2:
    st.markdown("### 📚 Study Hours Trend")
    st.line_chart(student_df["study_hours"])

col3, col4 = st.columns(2)

with col3:
    st.markdown("### 😓 Stress Level Trend")
    st.line_chart(student_df["stress_level"])

with col4:
    st.markdown("### 🧠 Mental Fatigue Trend")
    st.line_chart(student_df["mental_fatigue"])


st.markdown("### 📌 Student Summary Statistics")
st.dataframe(student_df.describe())
