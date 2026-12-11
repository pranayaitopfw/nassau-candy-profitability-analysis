
import pandas as pd

# STEP 1: Load cleaned dataset
df = pd.read_csv("data/cleaned_nassau_candy.csv")

# STEP 2: Group data by product
product = df.groupby("Product Name").agg(
    Sales=("Sales", "sum"),
    Cost=("Cost", "sum"),
    Profit=("Gross Profit", "sum"),
    Units=("Units", "sum")
)

# STEP 3: Calculate cost and profit metrics
product["Cost (%)"] = (
    product["Cost"] / product["Sales"]
) * 100

product["Gross Margin (%)"] = (
    product["Profit"] / product["Sales"]
) * 100

product["Cost per Unit"] = (
    product["Cost"] / product["Units"]
)

product["Profit per Unit"] = (
    product["Profit"] / product["Units"]
)

# STEP 4: Show products with highest cost percentage
print("\nHIGHEST COST PERCENTAGE")
print("=" * 50)

print(
    product.sort_values(
        "Cost (%)", ascending=False
    ).round(2).to_string()
)

# STEP 5: Show products with lowest profit per unit
print("\nLOWEST PROFIT PER UNIT")

print(
    product.sort_values(
        "Profit per Unit"
    ).head(5).round(2).to_string()
)

# STEP 6: Division cost analysis
division = df.groupby("Division").agg(
    Sales=("Sales", "sum"),
    Cost=("Cost", "sum"),
    Profit=("Gross Profit", "sum")
)

division["Cost (%)"] = (
    division["Cost"] / division["Sales"]
) * 100

division["Gross Margin (%)"] = (
    division["Profit"] / division["Sales"]
) * 100

print("\nDIVISION COST ANALYSIS")
print(division.round(2).to_string())

# STEP 7: Save results
product.to_csv("reports/cost_diagnostics.csv")
division.to_csv("reports/division_cost_analysis.csv")

print("\nCOST DIAGNOSTICS COMPLETED!")
