
from pathlib import Path

import streamlit as st
import pandas as pd
import plotly.express as px

# --------------------------------------------------
# 1. PAGE SETTINGS
# --------------------------------------------------

st.set_page_config(
    page_title="Nassau Candy Analytics",
    page_icon="🍫",
    layout="wide"
)

st.title("🍫 Nassau Candy Distributor")
st.subheader("Product Line Profitability & Margin Performance")
st.caption("Interactive Business Intelligence Dashboard")

# Use a reliable path to the dataset
PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = PROJECT_ROOT / "data" / "cleaned_nassau_candy.csv"


# --------------------------------------------------
# 2. LOAD DATA
# --------------------------------------------------

@st.cache_data
def load_data():
    data = pd.read_csv(DATA_PATH)

    data["Order Date"] = pd.to_datetime(
        data["Order Date"], errors="coerce", dayfirst=True
    )

    return data


df = load_data()

# --------------------------------------------------
# 3. FACTORY MAPPING FROM PROJECT BRIEF
# --------------------------------------------------

factory_mapping = {
    "Wonka Bar - Nutty Crunch Surprise": "Lot's O' Nuts",
    "Wonka Bar - Fudge Mallows": "Lot's O' Nuts",
    "Wonka Bar -Scrumdiddlyumptious": "Lot's O' Nuts",
    "Wonka Bar - Milk Chocolate": "Wicked Choccy's",
    "Wonka Bar - Triple Dazzle Caramel": "Wicked Choccy's",

    "Laffy Taffy": "Sugar Shack",
    "SweeTARTS": "Sugar Shack",
    "Nerds": "Sugar Shack",
    "Fun Dip": "Sugar Shack",
    "Fizzy Lifting Drinks": "Sugar Shack",

    "Everlasting Gobstopper": "Secret Factory",
    "Lickable Wallpaper": "Secret Factory",
    "Wonka Gum": "Secret Factory",

    "Hair Toffee": "The Other Factory",
    "Kazookles": "The Other Factory"
}

# --------------------------------------------------
# 4. SIDEBAR FILTERS
# --------------------------------------------------

st.sidebar.header("Dashboard Filters")

divisions = ["All"] + sorted(
    df["Division"].dropna().unique().tolist()
)

selected_division = st.sidebar.selectbox(
    "Select Division",
    divisions
)

search_product = st.sidebar.text_input(
    "Search Product",
    placeholder="Enter product name..."
)

# Apply filters
filtered_df = df.copy()

if selected_division != "All":
    filtered_df = filtered_df[
        filtered_df["Division"] == selected_division
    ]

if search_product.strip():
    filtered_df = filtered_df[
        filtered_df["Product Name"].str.contains(
            search_product.strip(),
            case=False,
            na=False,
            regex=False
        )
    ]

# --------------------------------------------------
# 5. HANDLE EMPTY FILTER RESULTS
# --------------------------------------------------

if filtered_df.empty:
    st.warning("No products match the selected filters.")
    st.stop()

# --------------------------------------------------
# 6. BUSINESS OVERVIEW
# --------------------------------------------------

st.header("1. Business Overview")

total_sales = filtered_df["Sales"].sum()
total_cost = filtered_df["Cost"].sum()
total_profit = filtered_df["Gross Profit"].sum()

gross_margin = (
    total_profit / total_sales * 100
    if total_sales else 0
)

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Sales", f"${total_sales:,.2f}")
col2.metric("Total Cost", f"${total_cost:,.2f}")
col3.metric("Gross Profit", f"${total_profit:,.2f}")
col4.metric("Gross Margin", f"{gross_margin:.2f}%")

st.divider()

# --------------------------------------------------
# 7. PRODUCT PROFITABILITY
# --------------------------------------------------

st.header("2. Product Profitability Analysis")

product = filtered_df.groupby("Product Name").agg(
    Sales=("Sales", "sum"),
    Cost=("Cost", "sum"),
    Profit=("Gross Profit", "sum"),
    Units=("Units", "sum")
).reset_index()

product["Gross Margin (%)"] = (
    product["Profit"] / product["Sales"] * 100
)

product["Cost per Unit"] = (
    product["Cost"] / product["Units"]
)

product["Profit per Unit"] = (
    product["Profit"] / product["Units"]
)

product["Revenue Contribution (%)"] = (
    product["Sales"] / product["Sales"].sum() * 100
)

product["Profit Contribution (%)"] = (
    product["Profit"] / product["Profit"].sum() * 100
)

st.subheader("Product Margin Ranking")

margin_ranking = product.sort_values(
    "Gross Margin (%)", ascending=False
)

fig1 = px.bar(
    margin_ranking,
    x="Product Name",
    y="Gross Margin (%)",
    color="Gross Margin (%)",
    title="Gross Margin by Product",
    text_auto=".1f"
)

fig1.update_layout(xaxis_tickangle=-35)
st.plotly_chart(fig1, use_container_width=True)

st.subheader("Product Profitability Table")

st.dataframe(
    product.sort_values("Profit", ascending=False).round(2),
    use_container_width=True,
    hide_index=True
)

# --------------------------------------------------
# 8. SALES VS PROFIT
# --------------------------------------------------

st.header("3. High Sales vs Actual Profitability")

fig2 = px.scatter(
    product,
    x="Sales",
    y="Profit",
    size="Units",
    color="Gross Margin (%)",
    hover_name="Product Name",
    hover_data=["Cost", "Profit per Unit"],
    title="Product Sales vs Gross Profit"
)

st.plotly_chart(fig2, use_container_width=True)

# --------------------------------------------------
# 9. DIVISION PERFORMANCE
# --------------------------------------------------

st.header("4. Division Performance")

division = filtered_df.groupby("Division").agg(
    Sales=("Sales", "sum"),
    Cost=("Cost", "sum"),
    Profit=("Gross Profit", "sum")
).reset_index()

division["Gross Margin (%)"] = (
    division["Profit"] / division["Sales"] * 100
)

fig3 = px.bar(
    division,
    x="Division",
    y="Gross Margin (%)",
    color="Division",
    text_auto=".2f",
    title="Gross Margin by Division"
)

st.plotly_chart(fig3, use_container_width=True)

st.dataframe(
    division.round(2),
    use_container_width=True,
    hide_index=True
)

# --------------------------------------------------
# 10. PARETO ANALYSIS
# --------------------------------------------------

st.header("5. Profit Contribution & Pareto Analysis")

pareto = product.sort_values(
    "Profit", ascending=False
).copy()

pareto["Cumulative Profit (%)"] = (
    pareto["Profit Contribution (%)"].cumsum()
)

fig4 = px.bar(
    pareto,
    x="Product Name",
    y="Cumulative Profit (%)",
    title="Cumulative Product Profit Contribution",
    text_auto=".1f"
)

fig4.add_hline(
    y=80,
    line_dash="dash",
    annotation_text="80% reference"
)

fig4.update_layout(xaxis_tickangle=-35)

st.plotly_chart(fig4, use_container_width=True)

products_for_80 = (
    pareto["Cumulative Profit (%)"] < 80
).sum() + 1

st.metric(
    "Products Needed to Reach 80% of Profit",
    products_for_80
)

# --------------------------------------------------
# 11. MONTHLY SALES TRENDS
# --------------------------------------------------

st.header("6. Monthly Sales & Profit Trends")

monthly = filtered_df.dropna(
    subset=["Order Date"]
).copy()

monthly["Month"] = (
    monthly["Order Date"].dt.to_period("M").astype(str)
)

monthly_analysis = monthly.groupby("Month").agg(
    Sales=("Sales", "sum"),
    Profit=("Gross Profit", "sum")
).reset_index()

fig5 = px.line(
    monthly_analysis,
    x="Month",
    y=["Sales", "Profit"],
    markers=True,
    title="Monthly Sales and Gross Profit"
)

st.plotly_chart(fig5, use_container_width=True)

# --------------------------------------------------
# 12. COST AND PROFIT PER UNIT
# --------------------------------------------------

st.header("7. Cost & Profit per Unit Diagnostics")

unit_metrics = product.sort_values(
    "Profit per Unit"
)

fig6 = px.bar(
    unit_metrics,
    x="Product Name",
    y=["Cost per Unit", "Profit per Unit"],
    barmode="group",
    title="Cost per Unit vs Profit per Unit"
)

fig6.update_layout(xaxis_tickangle=-35)

st.plotly_chart(fig6, use_container_width=True)

st.dataframe(
    unit_metrics[
        [
            "Product Name",
            "Cost per Unit",
            "Profit per Unit",
            "Gross Margin (%)"
        ]
    ].round(2),
    use_container_width=True,
    hide_index=True
)

# --------------------------------------------------
# 13. MARGIN RISK ALERTS
# --------------------------------------------------

st.header("8. Margin Risk Analysis")

risk_limit = st.slider(
    "Minimum acceptable gross margin (%)",
    min_value=0,
    max_value=100,
    value=50
)

risk_products = product[
    product["Gross Margin (%)"] < risk_limit
].sort_values("Gross Margin (%)")

if risk_products.empty:
    st.success("No products are below the selected margin.")
else:
    st.warning(
        f"{len(risk_products)} products need margin investigation."
    )

    st.dataframe(
        risk_products.round(2),
        use_container_width=True,
        hide_index=True
    )

# --------------------------------------------------
# 14. FACTORY-WISE PROFITABILITY
# --------------------------------------------------

st.header("9. Factory-wise Profitability")

factory_df = filtered_df.copy()

factory_df["Factory"] = factory_df[
    "Product Name"
].map(factory_mapping)

factory_analysis = factory_df.groupby("Factory").agg(
    Sales=("Sales", "sum"),
    Cost=("Cost", "sum"),
    Profit=("Gross Profit", "sum"),
    Units=("Units", "sum")
).reset_index()

factory_analysis["Gross Margin (%)"] = (
    factory_analysis["Profit"] / factory_analysis["Sales"] * 100
)

fig7 = px.bar(
    factory_analysis,
    x="Factory",
    y="Profit",
    color="Factory",
    title="Gross Profit by Factory",
    text_auto=".2f"
)

st.plotly_chart(fig7, use_container_width=True)

st.dataframe(
    factory_analysis.round(2),
    use_container_width=True,
    hide_index=True
)

st.caption(
    "Factory assignments are based on the product-to-factory "
    "mapping supplied in the project brief, not a factory column "
    "in the original CSV."
)

# --------------------------------------------------
# 15. DOWNLOAD FILTERED ANALYSIS
# --------------------------------------------------

st.header("10. Download Analysis")

csv_data = product.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download Product Profitability CSV",
    data=csv_data,
    file_name="product_profitability_report.csv",
    mime="text/csv"
)

st.divider()

st.caption(
    "Nassau Candy Distributor | Product Line Profitability "
    "& Margin Performance Analysis"
)
