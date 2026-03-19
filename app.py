import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# ------------------------------
# Dashboard Title
# ------------------------------
st.markdown("## 🏢 Sales Dashboard")
st.markdown("Analyze revenue, profits, and product performance across regions and dates")

# ------------------------------
# Load Data
# ------------------------------
data = pd.read_csv("sales.csv")
data["Date"] = pd.to_datetime(data["Date"])

# ------------------------------
# Sidebar Filters
# ------------------------------
st.sidebar.header("Filter Options")
region = st.sidebar.multiselect(
    "Select Region",
    options=data["Region"].unique(),
    default=data["Region"].unique()
)
product = st.sidebar.multiselect(
    "Select Product",
    options=data["Product"].unique(),
    default=data["Product"].unique()
)
date_range = st.sidebar.date_input(
    "Select Date Range",
    [data["Date"].min(), data["Date"].max()]
)

# Apply Filters
filtered_data = data[
    (data["Region"].isin(region)) &
    (data["Product"].isin(product)) &
    (data["Date"] >= pd.to_datetime(date_range[0])) &
    (data["Date"] <= pd.to_datetime(date_range[1]))
]

# ------------------------------
# Key Metrics
# ------------------------------
st.subheader("📈 Key Metrics")
col1, col2, col3 = st.columns(3)

total_sales = filtered_data["Sales"].sum()
total_profit = filtered_data["Profit"].sum()
avg_profit = filtered_data["Profit"].mean()

col1.metric("Total Sales", f"${total_sales:,.0f}")
col2.metric("Total Profit", f"${total_profit:,.0f}")
col3.metric("Average Profit/Sale", f"${avg_profit:,.2f}")

# ------------------------------
# Sales Trend Over Time (Line Chart)
# ------------------------------
st.subheader("Sales Trend Over Time")
sales_trend = filtered_data.groupby("Date")["Sales"].sum()

fig, ax = plt.subplots(figsize=(8,4))
ax.plot(sales_trend.index, sales_trend.values, marker='o', color='#1f77b4')
ax.set_ylabel("Sales ($)")
ax.set_xlabel("Date")
ax.set_title("Sales Over Time")
ax.grid(True)
st.pyplot(fig)

# ------------------------------
# Sales by Product (Bar Chart)
# ------------------------------
st.subheader("Sales by Product")
product_sales = filtered_data.groupby("Product")["Sales"].sum()

fig2, ax2 = plt.subplots(figsize=(6,4))
product_sales.plot(kind="bar", color=['#1f77b4','#ff7f0e','#2ca02c'], ax=ax2)
ax2.set_ylabel("Sales ($)")
ax2.set_xlabel("Product")
ax2.set_title("Product Performance")
st.pyplot(fig2)

# ------------------------------
# Profit by Region (Pie Chart)
# ------------------------------
st.subheader("Profit by Region")
region_profit = filtered_data.groupby("Region")["Profit"].sum()

fig3, ax3 = plt.subplots(figsize=(5,5))
ax3.pie(region_profit, labels=region_profit.index, autopct='%1.1f%%', startangle=90, colors=['#1f77b4','#ff7f0e','#2ca02c'])
ax3.set_title("Profit Distribution by Region")
st.pyplot(fig3)

# ------------------------------
# Data Table with Formatting
# ------------------------------
st.subheader("Sales Data Table")
st.dataframe(filtered_data.style.format({"Sales":"${:,.0f}", "Profit":"${:,.0f}"}))