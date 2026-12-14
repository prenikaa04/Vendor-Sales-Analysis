# 📦 Vendor Sales & Performance Analysis | Python, SQL & Power BI

## 📌 Project Overview
An end to end retail vendor and inventory analytics project consolidating seven separate tables covering purchases, sales, pricing, vendor invoices, freight, and beginning or ending inventory into a structured dataset of **10,692 vendor brand records**. Built to evaluate vendor concentration, bulk purchasing economics, profit margins, and slow moving inventory, the workflow combines automated SQL and Python ingestion, data cleaning, exploratory and statistical analysis in Python, and interactive visualization in Power BI.

## 🎯 Business Problem
Managing supplier relationships and inventory across thousands of products requires visibility into cost structures, margin differences, and unsold stock. This analysis addresses six practical business questions:
* Which brands exhibit low sales volume but high profit margins, making them strong candidates for targeted promotion or pricing adjustments?
* How concentrated are total purchases across top vendors, and what supply chain risks does that create?
* How significantly does bulk purchasing reduce unit purchase prices compared to smaller order sizes?
* Which vendors carry the highest unsold inventory capital and lowest stock turnover?
* Do top performing and low performing vendors operate under statistically different profit margin profiles?
* How can vendor, pricing, and inventory metrics be surfaced in an interactive dashboard for ongoing monitoring?

## 🗂️ Dataset
* **Source Tables:** Seven relational tables covering purchase records, sales transactions, product pricing, vendor invoices, freight costs, beginning inventory, and ending inventory.
* **Consolidated Scope:** **10,692 vendor brand records** across 16 core analytical features (`vendor_number`, `brand`, `purchase_price`, `actual_price`, `volume`, `total_purchase_quantity`, `total_purchase_dollars`, `total_sales_dollars`, `total_sales_price`, `total_sales_quantity`, `total_excise_tax`, `freight_cost`, `gross_profit`, `profit_margin`, `stock_turnover`, and `sales_to_purchase_ratio`).
* **Data Filtering Applied:** Removed loss making records (`gross_profit <= 0`), zero or negative margin records (`profit_margin <= 0`), and unsold items (`total_sales_quantity = 0`) prior to statistical modeling so profitability comparisons reflect active, revenue generating products.

## 🛠️ Tools & Stack
* **Data Wrangling & Statistical Analysis:** Python, pandas, NumPy, SciPy, Jupyter Notebook
* **Database & Data Consolidation:** SQL, Python (`get_vendor_sales.py`, `ingestion_script.ipynb`)
* **Visualization & BI:** Power BI, Matplotlib, Seaborn

## 🔄 Project Workflow
1. **Data Ingestion & Table Consolidation:** Extracted and merged seven raw operational tables into a unified vendor level summary (`vendor_sales.csv`) using Python and SQL scripts (`ingestion_script.ipynb` and `get_vendor_sales.py`).
2. **Data Cleaning & Feature Engineering:** Validated data types, resolved inconsistencies, engineered profitability and inventory metrics (`gross_profit`, `profit_margin`, `stock_turnover`, `sales_to_purchase_ratio`), and filtered out zero sales and negative margin anomalies (`vendor_data_cleaning.ipynb`).
3. **Exploratory Data Analysis (EDA):** Examined summary distributions, skewness, extreme outliers (purchase prices up to $5,681.81 vs. $24.39 mean; freight costs ranging from $0.09 to $257,032.07), and feature correlations, identifying a near perfect linear relationship ($r = 0.999$) between purchase quantity and sales quantity (`vendor_data_analysis.ipynb`).
4. **Statistical & Hypothesis Testing:** Evaluated 95% confidence intervals and conducted hypothesis testing ($H_0$: no difference in profit margins between top and low performing vendors), rejecting $H_0$ to confirm statistically distinct margin structures across vendor tiers.
5. **Dashboard & Executive Reporting:** Built an interactive Power BI dashboard (`Vendor Performance Dashboard.pbix`) and compiled an executive insights report (`Vendor Sales & Performance Final Report.pdf`).

## 💡 Key Findings
* **Vendor Purchase Concentration:** The **top 10 vendors account for 65.69%** of total purchases (led by Diageo North America Inc at 16.3%, Martignetti Companies at 8.3%, Pernod Ricard USA at 7.8%, and Jim Beam Brands Company at 7.6%), while all remaining vendors represent 34.31%.
* **Bulk Purchasing Cost Savings:** Large bulk orders achieve an average unit purchase price of **$10.78**, representing a **72% cost reduction** compared to small orders (**$39.07** per unit) and outperforming medium orders (**$15.49** per unit).
* **Unsold Inventory Capital:** **$2.71M** is tied up in unsold inventory across slow moving stock, with the highest unsold balances held by Diageo North America Inc ($722.21K), Jim Beam Brands Company ($554.67K), and Pernod Ricard USA ($470.63K), alongside low turnover suppliers such as Alisa Carr Beverages (0.62 turnover).
* **High Margin Growth Opportunities:** **198 brands** combine low sales volume with high profit margins, highlighting untapped potential for targeted promotions and pricing adjustments.
* **Vendor Margin Divergence (95% CI & Hypothesis Test):** Low performing vendors maintain a significantly higher mean profit margin of **41.55%** (95% CI: 40.48% to 42.62%) compared to **31.17%** (95% CI: 30.74% to 31.61%) for top performing vendors, confirming that high volume leaders rely on scale while lower volume vendors carry wider unit margins.

## 📊 Power BI Dashboard
Developed an interactive Power BI report (`Vendor Performance Dashboard.pbix`) to track supplier and inventory performance:
* **KPI Summary Cards:** Total sales, total purchases, gross profit, average profit margin, and unsold inventory value.
* **Vendor & Brand Breakdowns:** Top vendor purchase contributions, brand margin vs. sales scatter analysis, and order size unit cost comparisons.
* **Inventory & Turnover Views:** Stock turnover rankings and unsold capital distribution across suppliers.

## ✅ Business Recommendations
* **Promote High Margin, Low Sales Brands:** Launch targeted marketing campaigns and strategic pricing adjustments across the 198 high margin, low volume brands to accelerate sales without eroding margins.
* **Mitigate Supplier Concentration Risk:** Diversify sourcing beyond the top 10 vendors (65.69% of purchases) to strengthen supply chain resilience.
* **Consolidate Orders for Bulk Discounts:** Shift eligible small and medium procurement orders toward bulk tiers to capture up to 72% unit cost savings.
* **Clear Slow Moving Inventory:** Adjust reorder quantities, revise storage allocation, and run targeted clearance promotions to unlock the $2.71M tied up in unsold stock.
* **Tailor Strategy by Vendor Tier:** Focus on cost efficiency and bundled promotions for high volume vendors (31.17% mean margin), while expanding distribution reach and visibility for high margin, low volume vendors (41.55% mean margin).

## 📁 Project Structure

```text
vendor-sales-performance/
├── README.md
├── Vendor Performance Dashboard.pbix
├── Vendor Sales & Performance Final Report.pdf
├── get_vendor_sales.py
├── ingestion_script.ipynb
├── vendor_data_analysis.ipynb
├── vendor_data_cleaning.ipynb
└── vendor_sales.csv
