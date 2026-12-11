
import pandas as pd
import matplotlib.pyplot as plt

# STEP 1: Load cleaned dataset
df = pd.read_csv("data/cleaned_nassau_candy.csv")

# Convert order date
df["Order Date"] = pd.to_datetime(df["Order Date"])

print("EDA STARTED")
print("=" * 40)

# STEP 2: Overall business performance
total_sales = df["Sales"].sum()
total_profit = df["Gross Profit"].sum()
total_cost = df["Cost"].sum()

overall_margin = (total_profit / total_sales) * 100

print("\nOVERALL BUSINESS PERFORMANCE")
print("Total Sales:", round(total_sales, 2))
print("Total Cost:", round(total_cost, 2))
print("Total Profit:", round(total_profit, 2))
print("Gross Margin:", round(overall_margin, 2), "%")

# STEP 3: Division-wise analysis
division_analysis = df.groupby("Division").agg(
    Sales=("Sales", "sum"),
    Profit=("Gross Profit", "sum"),
    Cost=("Cost", "sum"),
    Units=("Units", "sum")
)

division_analysis["Gross Margin (%)"] = (
    division_analysis["Profit"] /
    division_analysis["Sales"]
) * 100

print("\nDIVISION PERFORMANCE")
print(division_analysis.round(2))

# STEP 4: Product-wise analysis
product_analysis = df.groupby("Product Name").agg(
    Sales=("Sales", "sum"),
    Profit=("Gross Profit", "sum"),
    Cost=("Cost", "sum"),
    Units=("Units", "sum")
)

product_analysis["Gross Margin (%)"] = (
    product_analysis["Profit"] /
    product_analysis["Sales"]
) * 100

print("\nTOP 5 PRODUCTS BY PROFIT")
print(
    product_analysis.sort_values(
        "Profit", ascending=False
    ).head(5).round(2)
)

# STEP 5: Lowest margin products
print("\nBOTTOM 5 PRODUCTS BY MARGIN")
print(
    product_analysis.sort_values(
        "Gross Margin (%)"
    ).head(5).round(2)
)

# STEP 6: Monthly sales analysis
df["Month"] = df["Order Date"].dt.to_period("M")

monthly_sales = df.groupby("Month")["Sales"].sum()

print("\nMONTHLY SALES")
print(monthly_sales)

# STEP 7: Save analysis results
division_analysis.to_csv(
    "reports/division_analysis.csv"
)

product_analysis.to_csv(
    "reports/product_analysis.csv"
)

monthly_sales.to_csv(
    "reports/monthly_sales.csv"
)

# STEP 8: Create division profit chart
plt.figure(figsize=(9, 5))

division_analysis["Profit"].plot(
    kind="bar",
    title="Gross Profit by Division"
)

plt.ylabel("Gross Profit ($)")
plt.xlabel("Division")
plt.xticks(rotation=0)
plt.tight_layout()

plt.savefig("visuals/division_profit.png")
plt.show()

# STEP 9: Create top 5 product chart
top_products = product_analysis.sort_values(
    "Profit", ascending=False
).head(5)

plt.figure(figsize=(10, 5))

top_products["Profit"].plot(
    kind="bar",
    title="Top 5 Products by Gross Profit"
)

plt.ylabel("Gross Profit ($)")
plt.xticks(rotation=30, ha="right")
plt.tight_layout()

plt.savefig("visuals/top_products_profit.png")
plt.show()

# STEP 10: Monthly sales chart
plt.figure(figsize=(12, 5))

monthly_sales.plot(
    kind="line",
    marker="o",
    title="Monthly Sales Trend"
)

plt.ylabel("Sales ($)")
plt.xlabel("Month")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("visuals/monthly_sales.png")
plt.show()

print("\nEDA COMPLETED SUCCESSFULLY!")
