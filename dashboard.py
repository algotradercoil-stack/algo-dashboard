import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# טוען את הקובץ שלך
df = pd.read_csv("algo_dashboard_data.csv")

st.title("📊 Algo Dashboard")

# גרף Equity Curve
st.subheader("Equity Curve")
fig, ax = plt.subplots(figsize=(10,5))
ax.plot(pd.to_datetime(df["Date"]), df["Equity"], color="blue")
ax.set_xlabel("תאריך")
ax.set_ylabel("Equity")
ax.set_title("Equity Growth Over Time")
st.pyplot(fig)

# גרף Weekly PnL
st.subheader("Weekly PnL")
fig, ax = plt.subplots(figsize=(10,5))
ax.bar(pd.to_datetime(df["Date"]), df["Weekly_Sum"], color="orange")
ax.set_xlabel("תאריך")
ax.set_ylabel("Weekly PnL")
ax.set_title("Weekly Profit & Loss")
st.pyplot(fig)

# טבלה
st.subheader("נתונים גולמיים")
st.dataframe(df)