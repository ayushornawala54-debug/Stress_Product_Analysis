import streamlit as st

st.set_page_config(page_title="Conclusion & Future Scope", layout="wide")

st.title("📌 Conclusion & Future Scope")


st.header("✅ Conclusion")

st.markdown("""
This project successfully analyzes and predicts **student productivity** using
lifestyle, academic, and mental health factors such as:

- Sleep duration
- Study habits
- Screen time
- Stress level
- Mental fatigue
- Attendance

A **Random Forest Regression model** was trained on **1050 daily student records**
derived from 30 students over multiple days.

The model achieved:
- **High R² score**, indicating strong prediction accuracy
- **Low MAE**, showing minimal prediction error

The Streamlit dashboard allows:
- Real-time productivity prediction
- Visualization of feature importance
- Student-wise trend analysis
- Data-driven insights for academic performance improvement
""")


st.header("🌍 Real-world Applications")

st.markdown("""
- **Colleges & Universities** can monitor student well-being
- **Counselors** can identify high-stress or low-productivity students early
- **Students** can self-analyze habits and improve performance
- **EdTech platforms** can personalize learning strategies
""")


st.header("🚀 Future Scope")

st.markdown("""
The project can be enhanced in several ways:

- Integration with **real-time data** from mobile apps or wearables
- Adding **psychological survey-based inputs**
- Using **Deep Learning models** (LSTM for time-series data)
- Creating **role-based dashboards** (Student / Faculty / Admin)
- Deploying the application on **cloud platforms** like AWS or Azure
- Connecting to a **live database** instead of CSV files
""")


st.success("This project demonstrates the effective use of data science and machine learning for educational analytics.")
