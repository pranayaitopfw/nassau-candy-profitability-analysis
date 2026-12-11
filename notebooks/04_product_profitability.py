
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

# STEP 3: Calculate profitability metrics
product["Gross Margin (%)"] = (
    product["Profit"] / product["Sales"]
) * 100

product["Profit per Unit"] = (
    product["Profit"] / product["Units"]
)

product["Revenue Contribution (%)"] = (
    product["Sales"] / product["Sales"].sum()
) * 100

product["Profit Contribution (%)"] = (
    product["Profit"] / product["Profit"].sum()
) * 100

# STEP 4: Rank products
product["Profit Rank"] = (
    product["Profit"].rank(ascending=False, method="min")
)

product["Margin Rank"] = (
    product["Gross Margin (%)"].rank(
        ascending=False, method="min"
    )
)

# STEP 5: Categorize products using median values
sales_median = product["Sales"].median()
margin_median = product["Gross Margin (%)"].median()

def classify_product(row):
    high_sales = row["Sales"] >= sales_median
    high_margin = row["Gross Margin (%)"] >= margin_median

    if high_sales and high_margin:
        return "High Sales - High Margin"
    elif high_sales and not high_margin:
        return "High Sales - Low Margin"
    elif not high_sales and high_margin:
        return "Low Sales - High Margin"
    else:
        return "Low Sales - Low Margin"

product["Product Category"] = product.apply(
    classify_product, axis=1
)

# STEP 6: Display results
print("\nPRODUCT PROFITABILITY ANALYSIS")
print("=" * 50)

print("\nTOP 5 PRODUCTS BY PROFIT")
print(
    product.sort_values(
        "Profit", ascending=False
    ).head(5).round(2).to_string()
)

print("\nTOP 5 PRODUCTS BY GROSS MARGIN")
print(
    product.sort_values(
        "Gross Margin (%)", ascending=False
    ).head(5).round(2).to_string()
)

print("\nBOTTOM 5 PRODUCTS BY GROSS MARGIN")
print(
    product.sort_values(
        "Gross Margin (%)"
    ).head(5).round(2).to_string()
)

print("\nPRODUCT CATEGORY SUMMARY")
print(product["Product Category"].value_counts())

# STEP 7: Save results
product = product.round(2)
product.to_csv("reports/product_profitability.csv")

print("\nSUCCESS! Product analysis saved.")
print("File: reports/product_profitability.csv")
