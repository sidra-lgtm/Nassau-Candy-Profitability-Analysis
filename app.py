import streamlit as st
import pandas as pd
import numpy as np

# PAGE CONFIGURATION
st.set_page_config(
    page_title="Nassau Candy Profitability Dashboard",
    layout="wide"
)

st.title("Nassau Candy Distributor")
st.subheader("Product Line Profitability & Margin Performance Analysis")

# LOAD DATASET
df = pd.read_csv("cleaned_nassau_data.csv")

df["Order Date"] = pd.to_datetime(
    df["Order Date"], errors="coerce"
)

# SIDEBAR FILTERS
st.sidebar.header("Dashboard Filters")

valid_dates = df["Order Date"].dropna()

if valid_dates.empty:
    st.error("No valid Order Dates found in the dataset.")
    st.stop()

min_date = valid_dates.min().date()
max_date = valid_dates.max().date()

date_range = st.sidebar.date_input(
    "Select Date Range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)

if isinstance(date_range, (tuple, list)) and len(date_range) == 2:
    start_date, end_date = date_range

    df = df[
        (df["Order Date"].dt.date >= start_date) &
        (df["Order Date"].dt.date <= end_date)
    ]

available_divisions = sorted(
    df["Division"].dropna().unique()
)

divisions = st.sidebar.multiselect(
    "Select Division",
    options=available_divisions,
    default=available_divisions
)

df = df[df["Division"].isin(divisions)]

search = st.sidebar.text_input("Search Product")

if search:
    df = df[
        df["Product Name"].str.contains(
            search, case=False, na=False
        )
    ]

if df.empty:
    st.warning("No records found for the selected filters.")
    st.stop()

# KPI CALCULATIONS
total_sales = df["Sales"].sum()
total_profit = df["Gross Profit"].sum()
total_cost = df["Cost"].sum()
total_units = df["Units"].sum()

gross_margin = (
    total_profit / total_sales * 100
    if total_sales != 0 else 0
)

# KPI CARDS
c1, c2, c3, c4 = st.columns(4)

c1.metric("Total Sales", f"${total_sales:,.2f}")
c2.metric("Gross Profit", f"${total_profit:,.2f}")
c3.metric("Total Cost", f"${total_cost:,.2f}")
c4.metric("Gross Margin", f"{gross_margin:.2f}%")

# PRODUCT PROFITABILITY ANALYSIS
st.header("Product Profitability Analysis")

product = df.groupby("Product Name").agg({
    "Sales": "sum",
    "Gross Profit": "sum",
    "Cost": "sum",
    "Units": "sum"
}).reset_index()

product["Gross Margin (%)"] = (
    product["Gross Profit"] /
    product["Sales"].replace(0, np.nan) * 100
)

product["Profit Per Unit"] = (
    product["Gross Profit"] /
    product["Units"].replace(0, np.nan)
)

product["Profit Contribution (%)"] = (
    product["Gross Profit"] / total_profit * 100
    if total_profit != 0 else 0
)

st.dataframe(
    product.sort_values("Gross Profit", ascending=False),
    use_container_width=True
)

# TOP 10 PROFITABLE PRODUCTS
st.header("Top 10 Profitable Products")

top_products = product.nlargest(10, "Gross Profit")

st.bar_chart(
    top_products.set_index("Product Name")["Gross Profit"]
)

# DIVISION-WISE ANALYSIS
st.header("Division-wise Performance")

division = df.groupby("Division").agg({
    "Sales": "sum",
    "Gross Profit": "sum",
    "Cost": "sum",
    "Units": "sum"
}).reset_index()

division["Gross Margin (%)"] = (
    division["Gross Profit"] /
    division["Sales"].replace(0, np.nan) * 100
)

st.dataframe(
    division,
    use_container_width=True
)

st.bar_chart(
    division.set_index("Division")[["Sales", "Gross Profit"]]
)

# MARGIN RISK ANALYSIS
st.header("Margin Risk Analysis")

product["Margin Risk"] = np.select(
    [
        product["Gross Margin (%)"].isna(),
        product["Gross Margin (%)"] <= 0,
        product["Gross Margin (%)"] < 20,
        product["Gross Margin (%)"] < 40
    ],
    [
        "Not Available",
        "Loss Making",
        "High Risk",
        "Moderate Risk"
    ],
    default="Healthy"
)

risk_analysis = product.sort_values(
    "Gross Margin (%)",
    ascending=True,
    na_position="first"
)

st.dataframe(
    risk_analysis[
        ["Product Name", "Sales", "Gross Profit",
         "Gross Margin (%)", "Margin Risk"]
    ],
    use_container_width=True
)

# PARETO ANALYSIS
st.header("Profit Contribution Analysis")

pareto = product.sort_values(
    "Gross Profit",
    ascending=False
).copy()

pareto["Cumulative Profit"] = (
    pareto["Gross Profit"].cumsum()
)

pareto["Cumulative Profit (%)"] = (
    pareto["Cumulative Profit"] / total_profit * 100
    if total_profit != 0 else 0
)

st.dataframe(
    pareto[
        ["Product Name", "Gross Profit",
         "Profit Contribution (%)",
         "Cumulative Profit (%)"]
    ],
    use_container_width=True
)

st.line_chart(
    pareto.set_index("Product Name")[
        "Cumulative Profit (%)"
    ]
)

st.success("Dashboard Loaded Successfully!")