
import pandas as pd

# STEP 1: Load cleaned data
df = pd.read_csv("data/cleaned_nassau_candy.csv")

# STEP 2: Calculate profit for each product
product = df.groupby("Product Name").agg(
    Sales=("Sales", "sum"),
    Profit=("Gross Profit", "sum")
)

# STEP 3: Sort products by profit
product = product.sort_values(
    "Profit", ascending=False
)

# STEP 4: Calculate profit contribution
total_profit = product["Profit"].sum()

product["Profit Contribution (%)"] = (
    product["Profit"] / total_profit
) * 100

# STEP 5: Calculate cumulative contribution
product["Cumulative Profit (%)"] = (
    product["Profit Contribution (%)"].cumsum()
)

# STEP 6: Find products needed to reach 80%
products_for_80 = (
    product["Cumulative Profit (%)"] < 80
).sum() + 1

print("\nPARETO PROFIT ANALYSIS")
print("=" * 50)

print("\nPRODUCT PROFIT CONTRIBUTION")
print(product.round(2).to_string())

print("\nTOTAL NUMBER OF PRODUCTS:", len(product))
print("PRODUCTS NEEDED TO REACH 80% PROFIT:",
      products_for_80)

print("\nPRODUCTS CONTRIBUTING TO 80% PROFIT:")
print(product.head(products_for_80).round(2).to_string())

# STEP 7: Division profit contribution
division = df.groupby("Division")["Gross Profit"].sum()

division_analysis = pd.DataFrame({
    "Profit": division
})

division_analysis["Profit Contribution (%)"] = (
    division_analysis["Profit"] / total_profit
) * 100

print("\nDIVISION PROFIT CONTRIBUTION")
print(division_analysis.round(2))

# STEP 8: Save results
product.to_csv("reports/pareto_analysis.csv")
division_analysis.to_csv("reports/division_profit_contribution.csv")

print("\nPARETO ANALYSIS COMPLETED!")
