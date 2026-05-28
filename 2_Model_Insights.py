import streamlit as st
import pandas as pd
import joblib
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.metrics import mean_absolute_error, r2_score

st.title("🤖 Model Insights & Performance")


DATA_PATH = r"C:\Users\1305m\Documents\Stress_Productivity_Analysis\data\student_data_large.csv"

df = pd.read_csv(DATA_PATH)

model = joblib.load("models/productivity_model.pkl")
model_columns = joblib.load("models/model_columns.pkl")


st.subheader("📌 Model Information")

st.markdown("""
- **Algorithm Used:** Random Forest Regressor  
- **Problem Type:** Regression  
- **Target Variable:** Productivity Score  
- **Why Random Forest?**  
  - Handles non-linear data  
  - Works well with mixed features  
  - Reduces overfitting using ensemble learning  
""")


df_encoded = pd.get_dummies(
    df,
    columns=["gender", "course", "stress_level"],
    drop_first=True
)


if "day" in df_encoded.columns:
    df_encoded = df_encoded.drop("day", axis=1)


X = df_encoded.reindex(columns=model_columns, fill_value=0)
y_true = df_encoded["productivity_score"]


y_pred = model.predict(X)


mae = mean_absolute_error(y_true, y_pred)
r2 = r2_score(y_true, y_pred)

st.subheader("📊 Model Performance Metrics")

col1, col2 = st.columns(2)
col1.metric("Mean Absolute Error (MAE)", round(mae, 3))
col2.metric("R² Score", round(r2, 3))


st.subheader("📈 Actual vs Predicted Productivity")

fig1, ax1 = plt.subplots()
ax1.scatter(y_true, y_pred)
ax1.set_xlabel("Actual Productivity")
ax1.set_ylabel("Predicted Productivity")
ax1.set_title("Actual vs Predicted Productivity Score")

st.pyplot(fig1)


st.subheader("⭐ Feature Importance")

importance = pd.Series(
    model.feature_importances_,
    index=model_columns
).sort_values(ascending=False)


st.dataframe(importance.head(10).reset_index().rename(
    columns={"index": "Feature", 0: "Importance"}
))


fig2, ax2 = plt.subplots()
sns.barplot(
    x=importance.head(10).values,
    y=importance.head(10).index,
    ax=ax2
)

ax2.set_title("Top 10 Important Features")

st.pyplot(fig2)


st.subheader("🧠 Key Insights from Model")

st.markdown("""
- Stress level, sleep hours, and mental fatigue strongly influence productivity  
- Random Forest achieved high accuracy with strong predictive performance  
- Model captures non-linear relationships effectively  
- This system can be extended for real-time student monitoring  
""")