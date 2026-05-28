import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt


st.title("📊 Data Overview – Student Stress & Productivity")


DATA_PATH = r"C:\Users\1305m\Documents\Stress_Productivity_Analysis\data\student_data_large.csv"
df = pd.read_csv(DATA_PATH)


st.subheader("📌 Dataset Summary")

col1, col2, col3 = st.columns(3)

col1.metric("Total Records", df.shape[0])
col2.metric("Total Students", df["student_id"].nunique())
col3.metric("Total Features", df.shape[1])


st.subheader("🔍 Sample Data Preview")
st.dataframe(df.head(10))


st.subheader("📈 Statistical Summary")
st.dataframe(df.describe())


st.subheader("🎚️ Filter Data by Stress Level")

stress_filter = st.selectbox(
    "Select Stress Level:",
    options=["All", "Low", "Medium", "High"]
)

if stress_filter != "All":
    filtered_df = df[df["stress_level"] == stress_filter]
else:
    filtered_df = df

st.write(f"Showing {filtered_df.shape[0]} records")
st.dataframe(filtered_df.head(10))


st.subheader("📉 Stress Level vs Productivity Score")

fig, ax = plt.subplots()
ax.scatter(
    df["stress_level"],
    df["productivity_score"]
)

ax.set_xlabel("Stress Level")
ax.set_ylabel("Productivity Score")
ax.set_title("Impact of Stress on Productivity")

st.pyplot(fig)


st.subheader("🧠 Key Observations")

st.markdown("""
- Higher stress levels generally lead to lower productivity scores  
- Sleep hours and physical activity show positive impact on productivity  
- Dataset contains daily observations generated from 30 real students  
- This dataset is suitable for predictive modeling and analysis  
""")
