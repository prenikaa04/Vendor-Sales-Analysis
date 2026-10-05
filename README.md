# Vendor Sales Analysis

## Project Overview

This project analyzes vendor sales, purchasing, profitability, pricing, and inventory performance to identify business insights and opportunities for improving operational efficiency and profitability.

## Business Objectives

The analysis aims to:

- Identify top vendors by sales and purchase contribution
- Identify brands with low sales but high profit margins
- Analyze the impact of bulk purchasing on unit costs
- Identify vendors with low inventory turnover
- Examine relationships between sales, purchases, pricing, and profitability
- Statistically validate differences in profit margins between vendor groups
- Provide actionable business recommendations


### Data Ingestion
Designed a structured ingestion workflow to load source data into SQLite and establish a consistent data foundation for subsequent transformation and analysis.

### Data Preparation
The project initially consisted of seven separate tables containing purchase, sales, pricing, vendor invoice, beginning inventory, and ending inventory information.

Cleaned and merged multiple source tables into a consolidated vendor sales DataFrame using reusable Python functions, with logging implemented throughout the process.

Relevant tables and fields were identified and combined into a consolidated dataset. The dataset was then cleaned by addressing inconsistencies, validating data types, and removing irrelevant or problematic records.

The final dataset was prepared for exploratory data analysis and further statistical and business analysis.

## Tools & Technologies

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- SQL
- Power BI
- Excel
- Jupyter Notebook

## Analysis Performed

### Exploratory Data Analysis
- Summary statistics
- Distribution analysis
- Outlier identification
- Correlation analysis

### Business Analysis
- Vendor sales and purchase contribution
- Brand profitability
- Bulk purchasing analysis
- Inventory turnover
- Unsold inventory capital
- Profit margin comparison
- Statistical hypothesis testing

## Key Findings

- The top 10 vendors contribute 65.69% of total purchases.
- 198 brands were identified as having lower sales but higher profit margins.
- Large orders have approximately 72% lower unit costs, with a unit cost of $10.78.
- Total unsold inventory capital is approximately $2.71M.
- Low-performing vendors maintain higher average profit margins than top-performing vendors.
- Statistical testing indicates a significant difference in profit margins between the two vendor groups.

## Recommendations

- Re-evaluate pricing for low-sales, high-margin brands.
- Diversify vendor partnerships to reduce supply-chain dependency.
- Leverage bulk purchasing while maintaining effective inventory management.
- Optimize slow-moving inventory.
- Enhance marketing and distribution strategies for low-performing vendors.

## Project Files

- `ingestion_script.ipynb` – Data ingestion and initial data loading workflow.
- `get_vendor_sales.py` – Data cleaning, transformation, and merging of source tables into the consolidated vendor sales dataset.
- `vendor_data_cleaning.ipynb` – Data cleaning and preparation.
- `vendor_data_analysis.ipynb` – Exploratory data analysis, statistical analysis, and business insights.
- `vendor_sales.csv` – Consolidated dataset used for analysis.
- `Vendor Performance Dashboard.pbix` – Interactive Power BI dashboard for vendor performance analysis.
- `Vendor Sales & Performance Analysis Report.pdf` – Final project report containing key findings, insights, and recommendations.
