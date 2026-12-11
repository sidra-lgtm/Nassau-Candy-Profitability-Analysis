import pandas as pd
import numpy as np

# STEP 1: Load Dataset

df = pd.read_excel("Nassau Candy Distributor.xlsx")

print("ORIGINAL DATASET SHAPE:")
print(df.shape)

# STEP 2: Check Column Names

print("\nCOLUMN NAMES:")
print(df.columns.tolist())

# STEP 3: Check Missing Values

print("\nMISSING VALUES:")
print(df.isnull().sum())

# STEP 4: Check Duplicate Records

print("\nDUPLICATE RECORDS:")
print(df.duplicated().sum())

# STEP 5: Check Data Types

print("\nDATA TYPES:")
print(df.dtypes)

# STEP 6: Convert Date Columns

df["Order Date"] = pd.to_datetime(
    df["Order Date"], errors="coerce"
)

df["Ship Date"] = pd.to_datetime(
    df["Ship Date"], errors="coerce"
)

# STEP 7: Check Invalid Values

print("\nZERO OR NEGATIVE UNITS:")
print((df["Units"] <= 0).sum())

print("\nNEGATIVE SALES:")
print((df["Sales"] < 0).sum())

print("\nNEGATIVE GROSS PROFIT:")
print((df["Gross Profit"] < 0).sum())

# STEP 8: Remove Exact Duplicate Rows

df = df.drop_duplicates()

# STEP 9: Handle Infinite Values

df.replace([np.inf, -np.inf], np.nan, inplace=True)

# STEP 10: Save Cleaned Dataset

df.to_csv("cleaned_nassau_data.csv", index=False)

print("\nCLEANED DATASET SHAPE:")
print(df.shape)

print("\nSTEP 1 COMPLETED SUCCESSFULLY!")
# STEP 2: EXPLORATORY DATA ANALYSIS

print("\n========== SALES AND PROFIT ANALYSIS ==========")

# Total Sales
total_sales = df["Sales"].sum()
print("TOTAL SALES:", round(total_sales, 2))

# Total Gross Profit
total_profit = df["Gross Profit"].sum()
print("TOTAL GROSS PROFIT:", round(total_profit, 2))

# Total Cost
total_cost = df["Cost"].sum()
print("TOTAL COST:", round(total_cost, 2))

# Total Units Sold
total_units = df["Units"].sum()
print("TOTAL UNITS SOLD:", total_units)

# Average Sales
print("AVERAGE SALES:", round(df["Sales"].mean(), 2))

# Average Gross Profit
print("AVERAGE GROSS PROFIT:", round(df["Gross Profit"].mean(), 2))

# Total Products
print("TOTAL UNIQUE PRODUCTS:", df["Product Name"].nunique())

# Total Divisions
print("TOTAL DIVISIONS:", df["Division"].nunique())

# Date Range
print("START DATE:", df["Order Date"].min())
print("END DATE:", df["Order Date"].max())

print("\nSTEP 2 COMPLETED SUCCESSFULLY!")
# STEP 3: KPI CALCULATION

print("\n========== KPI ANALYSIS ==========")

# Overall KPIs
total_sales = df["Sales"].sum()
total_profit = df["Gross Profit"].sum()
total_units = df["Units"].sum()

gross_margin = (
    total_profit / total_sales * 100
    if total_sales != 0 else 0
)

profit_per_unit = (
    total_profit / total_units
    if total_units != 0 else 0
)

print("TOTAL SALES:", round(total_sales, 2))
print("TOTAL GROSS PROFIT:", round(total_profit, 2))
print("TOTAL UNITS:", total_units)
print("GROSS MARGIN:", round(gross_margin, 2), "%")
print("PROFIT PER UNIT:", round(profit_per_unit, 2))

# Product Level Analysis
product_analysis = df.groupby("Product Name").agg({
    "Sales": "sum",
    "Gross Profit": "sum",
    "Cost": "sum",
    "Units": "sum"
}).reset_index()

# Calculate KPIs
product_analysis["Gross Margin (%)"] = (
    product_analysis["Gross Profit"] /
    product_analysis["Sales"].replace(0, np.nan) * 100
).fillna(0)

product_analysis["Profit Per Unit"] = (
    product_analysis["Gross Profit"] /
    product_analysis["Units"].replace(0, np.nan)
).fillna(0)

product_analysis["Revenue Contribution (%)"] = (
    product_analysis["Sales"] / total_sales * 100
    if total_sales != 0 else 0
)

product_analysis["Profit Contribution (%)"] = (
    product_analysis["Gross Profit"] / total_profit * 100
    if total_profit != 0 else 0
)

# Top 10 Profitable Products
top_products = product_analysis.sort_values(
    by="Gross Profit",
    ascending=False
).head(10)

print("\nTOP 10 PROFITABLE PRODUCTS:")
print(top_products.to_string(index=False))

# Save Product Analysis
product_analysis.to_csv(
    "product_profitability_analysis.csv",
    index=False
)

print("\nSTEP 3 COMPLETED SUCCESSFULLY!")
# STEP 4: DIVISION-WISE PROFITABILITY ANALYSIS

print("\n========== DIVISION ANALYSIS ==========")

# Group data by Division
division_analysis = df.groupby("Division").agg({
    "Sales": "sum",
    "Gross Profit": "sum",
    "Cost": "sum",
    "Units": "sum"
}).reset_index()

# Calculate Gross Margin
division_analysis["Gross Margin (%)"] = (
    division_analysis["Gross Profit"] /
    division_analysis["Sales"].replace(0, np.nan) * 100
).fillna(0)

# Calculate Profit Per Unit
division_analysis["Profit Per Unit"] = (
    division_analysis["Gross Profit"] /
    division_analysis["Units"].replace(0, np.nan)
).fillna(0)

# Revenue Contribution
division_analysis["Revenue Contribution (%)"] = (
    division_analysis["Sales"] / total_sales * 100
    if total_sales != 0 else 0
)

# Profit Contribution
division_analysis["Profit Contribution (%)"] = (
    division_analysis["Gross Profit"] / total_profit * 100
    if total_profit != 0 else 0
)

# Sort by Gross Profit
division_analysis = division_analysis.sort_values(
    by="Gross Profit",
    ascending=False
)

print("\nDIVISION-WISE PERFORMANCE:")
print(division_analysis.to_string(index=False))

# Save Division Analysis
division_analysis.to_csv(
    "division_profitability_analysis.csv",
    index=False
)

print("\nSTEP 4 COMPLETED SUCCESSFULLY!")
# STEP 5: DATA VISUALIZATION

import matplotlib.pyplot as plt
import numpy as np

print("\n========== CREATING CHARTS ==========")

# CHART 1: Division-wise Sales and Profit

x = np.arange(len(division_analysis["Division"]))
width = 0.35

plt.figure(figsize=(9, 5))

plt.bar(
    x - width/2,
    division_analysis["Sales"],
    width,
    label="Sales"
)

plt.bar(
    x + width/2,
    division_analysis["Gross Profit"],
    width,
    label="Gross Profit"
)

plt.xticks(x, division_analysis["Division"])
plt.title("Division-wise Sales and Gross Profit")
plt.xlabel("Division")
plt.ylabel("Amount")
plt.legend()
plt.tight_layout()
plt.savefig("division_sales_profit.png")
plt.close()


# CHART 2: Top 10 Profitable Products

plt.figure(figsize=(12, 6))

top_10 = product_analysis.sort_values(
    by="Gross Profit",
    ascending=False
).head(10)

plt.barh(
    top_10["Product Name"],
    top_10["Gross Profit"]
)

plt.title("Top 10 Profitable Products")
plt.xlabel("Gross Profit")
plt.ylabel("Product Name")
plt.gca().invert_yaxis()
plt.tight_layout()
plt.savefig("top_10_profitable_products.png")
plt.close()


# CHART 3: Gross Margin Distribution

plt.figure(figsize=(9, 5))

plt.hist(
    product_analysis["Gross Margin (%)"].dropna(),
    bins=20
)

plt.title("Product Gross Margin Distribution")
plt.xlabel("Gross Margin (%)")
plt.ylabel("Number of Products")
plt.tight_layout()
plt.savefig("gross_margin_distribution.png")
plt.close()

print("\n3 CHARTS CREATED SUCCESSFULLY!")
# STEP 6: MARGIN RISK ANALYSIS

print("\n========== MARGIN RISK ANALYSIS ==========")

# Identify Margin Risk
product_analysis["Margin Risk"] = np.select(
    [
        product_analysis["Gross Margin (%)"].isna(),
        product_analysis["Gross Margin (%)"] <= 0,
        product_analysis["Gross Margin (%)"] < 20,
        product_analysis["Gross Margin (%)"] < 40
    ],
    [
        "Not Available",
        "Loss Making",
        "High Risk",
        "Moderate Risk"
    ],
    default="Healthy"
)

# Sort Products by Lowest Margin
risk_analysis = product_analysis.sort_values(
    by="Gross Margin (%)",
    ascending=True,
    na_position="first"
)

# Display Risky Products
print("\nLOWEST MARGIN PRODUCTS:")

print(
    risk_analysis[
        ["Product Name", "Sales", "Gross Profit",
         "Gross Margin (%)", "Margin Risk"]
    ].head(10).to_string(index=False)
)

# Count Risk Categories
print("\nMARGIN RISK SUMMARY:")

print(risk_analysis["Margin Risk"].value_counts())

# Save Risk Analysis
risk_analysis.to_csv(
    "margin_risk_analysis.csv",
    index=False
)

print("\nSTEP 6 COMPLETED SUCCESSFULLY!")
# STEP 7: PARETO ANALYSIS

print("\n========== PARETO ANALYSIS ==========")

# Sort Products by Gross Profit
pareto_analysis = product_analysis.sort_values(
    by="Gross Profit",
    ascending=False
).copy()

# Calculate Total Profit
total_profit = pareto_analysis["Gross Profit"].sum()

# Calculate Cumulative Profit
pareto_analysis["Cumulative Profit"] = (
    pareto_analysis["Gross Profit"].cumsum()
)

# Calculate Cumulative Percentage
pareto_analysis["Cumulative Profit (%)"] = (
    pareto_analysis["Cumulative Profit"] / total_profit * 100
    if total_profit != 0 else 0
)

# Display Pareto Analysis
print("\nPARETO ANALYSIS:")

print(
    pareto_analysis[
        ["Product Name", "Gross Profit",
         "Profit Contribution (%)",
         "Cumulative Profit (%)"]
    ].head(15).to_string(index=False)
)

# Save Pareto Analysis
pareto_analysis.to_csv(
    "pareto_analysis.csv",
    index=False
)

# Create Pareto Chart
plt.figure(figsize=(12, 6))

plt.bar(
    pareto_analysis["Product Name"],
    pareto_analysis["Gross Profit"]
)

plt.xticks(rotation=90)
plt.title("Pareto Analysis - Product Profit Contribution")
plt.xlabel("Products")
plt.ylabel("Gross Profit")
plt.tight_layout()

plt.savefig("pareto_analysis.png")
plt.close()

print("\nSTEP 7 COMPLETED SUCCESSFULLY!")