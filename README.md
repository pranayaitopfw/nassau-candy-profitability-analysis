# Nassau Candy Distributor – Product Profitability Analysis

## Project Overview

This project focuses on analyzing product profitability and gross margin performance for Nassau Candy Distributor.

The objective is to identify high-profit products, evaluate products with high sales but low margins, compare division-wise profitability, and detect potential margin risks.

An interactive dashboard was developed using Python, Streamlit, and Plotly to present business insights.

## Project Objectives

- Identify the highest gross-profit products.
- Analyze high-sales and low-margin products.
- Compare profitability across business divisions.
- Perform Pareto analysis.
- Identify products with high cost percentages.
- Develop an interactive profitability dashboard.

## Dataset Information

- Dataset: Nassau Candy Distributor.csv
- Original Records: 10,194
- Original Columns: 18
- Cleaned Records: 10,194
- Cleaned Columns: 21

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Plotly
- Streamlit
- Visual Studio Code

## Project Structure

```text
Nassau-Candy-Analysis/
│
├── data/
│   ├── Nassau Candy Distributor.csv
│   └── cleaned_nassau_candy.csv
│
├── notebooks/
│   ├── 01_dataset_understanding.py
│   ├── 02_data_cleaning.py
│   ├── 03_exploratory_data_analysis.py
│   ├── 04_product_profitability.py
│   ├── 05_pareto_analysis.py
│   └── 06_cost_diagnostics.py
│
├── reports/
│   ├── Executive_Summary.docx
│   └── Nassau_Candy_Profitability_Analysis_Report.docx
│
├── visuals/
│
├── dashboard/
│   └── app.py
│
└── README.md
```

## Key Business Results

| Metric | Result |
|---|---:|
| Total Sales | $141,783.63 |
| Total Cost | $48,340.83 |
| Gross Profit | $93,442.80 |
| Gross Margin | 65.91% |
| Top 5 Product Profit Contribution | 95.06% |

## Major Findings

1. Scrumdiddlyumptious generated the highest gross profit.
2. The Chocolate division contributed 95.06% of total gross profit.
3. The top five products generated 95.06% of total gross profit.
4. Kazookles had the lowest gross margin at 7.69%.
5. The Other division had the highest cost percentage at 55.16%.

## Dashboard Features

- Sales, cost, profit, and margin KPIs.
- Division-wise filtering.
- Product search.
- Product profitability analysis.
- Sales versus profit comparison.
- Pareto analysis.
- Monthly sales and profit trends.
- Cost per unit and profit per unit analysis.
- Margin risk identification.
- Factory-wise profitability analysis.
- CSV export functionality.

## Installation and Execution

### 1. Clone the Repository

```bash
git clone https://github.com/pranayaitopfw/nassau-candy-profitability-analysis
cd Nassau-Candy-Analysis
```

### 2. Install Dependencies

```bash
python -m pip install pandas numpy matplotlib seaborn plotly streamlit
```

### 3. Run the Dashboard

```bash
python -m streamlit run dashboard/app.py
```

### 4. Open the Dashboard

Open the local URL displayed in your terminal, usually:

```text
http://localhost:8501
```

## Business Recommendations

- Investigate the cost structure of Kazookles.
- Protect the profitability of top-performing products.
- Monitor division-wise gross margins.
- Review pricing and purchasing costs.
- Reduce excessive dependence on a small group of products.

## Project Limitations

- Analysis is based on the available dataset.
- Gross profit does not include all operating expenses.
- Shipping dates contain unusually long durations and require source verification.
- Factory assignments are based on the project brief, not original dataset fields.

## Conclusion

This project demonstrates how Python-based data analytics can convert raw sales data into meaningful business insights.

The analysis supports better product profitability evaluation, cost monitoring, and data-driven decision-making.

---

**Project:** Product Line Profitability & Margin Performance Analysis  
**Organization:** Nassau Candy Distributor  
**Tools:** Python, Pandas, Plotly, Streamlit