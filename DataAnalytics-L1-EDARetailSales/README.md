# Retail Sales Exploratory Data Analysis

**Oasis Infobyte Internship · Data Analytics · Level 1**  
**Task:** EDA on Retail Sales Data

## Project overview

This project explores a sample of retail transactions to understand sales patterns, customer demographics and product-category performance. It includes a step-by-step Jupyter Notebook and a companion interactive Streamlit dashboard.

The aim is to turn the transaction data into clear observations that a business audience can understand—not to make claims the dataset cannot support.

## Project files

```text
DataAnalytics-L1-EDARetailSales/
├── app.py
├── Retail_Sales_EDA.ipynb
├── retail_sales_dataset.csv
├── README.md
├── requirements.txt
├── .gitignore
└── outputs/
    └── charts/
        ├── monthly_sales.png
        ├── quarterly_sales.png
        ├── customer_demographics.png
        ├── category_performance.png
        ├── correlation_heatmap.png
        └── avg_transaction_by_age.png
```

## Dataset

- **Rows:** 1,000 transactions
- **Columns:** 9
- **Date range:** 1 January 2023 to 1 January 2024
- **Missing values:** 0
- **Duplicate rows:** 0
- **Duplicate transaction IDs:** 0

The available fields are transaction ID, date, customer ID, gender, age, product category, quantity, price per unit and total amount.

The dataset does not specify a currency, so monetary-looking values are presented in the source dataset's units.

## Tools used

- Python
- Pandas and NumPy
- Matplotlib and Seaborn
- Plotly
- Streamlit
- Jupyter Notebook

## Run the project

### 1. Download or clone the repository

Open a terminal in this project folder. The CSV file must remain in the same folder as `app.py` and `Retail_Sales_EDA.ipynb`.

### 2. Create and activate a virtual environment (recommended)

**Windows**
```bash
python -m venv .venv
.venv\Scripts\activate
```

**macOS / Linux**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install the required libraries

```bash
pip install -r requirements.txt
```

### 4. Launch the interactive dashboard

```bash
streamlit run app.py
```

Streamlit will print a local address in the terminal (usually `http://localhost:8501`). Open that address in your browser.

The dashboard includes:
- KPI cards for total sales, transaction count, units sold and average transaction value
- Filters for transaction date, product category, gender and age group
- Monthly sales trend
- Sales by product category
- Transaction split by gender
- Average transaction value by age group
- Category performance table
- Filtered transaction view and CSV download

### 5. Open the Jupyter Notebook

```bash
jupyter notebook
```

Open `Retail_Sales_EDA.ipynb` and run the cells from top to bottom.

## Analysis and key findings

- Total recorded sales are **456,000** across 1,000 transactions.
- **May 2023** is the strongest month, with sales of **53,150**.
- **Q4 2023** is the strongest complete quarter at **126,190**. Q3 2023 is the weakest complete quarter at **96,045**.
- **Electronics** has the highest category revenue at **156,905**.
- **Clothing** has the highest transaction count (351) and units sold (894).
- **Beauty** has the highest average transaction value at **467.48**.
- The gender transaction split is close to even: Female 510 (51%) and Male 490 (49%).
- The 18–25 age group has the highest average transaction value at approximately **500.30**. The 46–55 group has the most transactions (229).

These are descriptive results from this dataset. They should not be treated as proof of what caused sales patterns.

## Business recommendations

1. Review the promotions, stock availability and campaign timing around the stronger complete quarters. Test any changes in weaker periods and measure the result.
2. Plan category inventory using both sales value and unit volume. Clothing leads unit volume, while Electronics leads revenue.
3. Explore whether campaigns aimed at younger customer groups perform differently, but test the result before increasing campaign spend.
4. Collect product-level, cost, discount, channel, location and repeat-customer data to support more detailed analysis.

## Data limitations

- The file contains product categories, not individual product names. A top-10 individual product ranking cannot be calculated.
- January 2024 contains only two transactions dated 1 January, so it is a partial month and should not be compared with full months.
- The data covers approximately one year, which is not enough to establish reliable year-over-year seasonality.
- Cost and margin fields are not available. Sales revenue is not the same as profit.
- Each customer ID appears once, so repeat-purchase and retention analysis are not supported.
- Promotion, sales channel and store/location fields are unavailable, so the reasons behind sales changes cannot be identified directly.

## Notes for presenting the project

A simple way to explain the work is:

1. I started by checking the dataset structure and data quality.
2. I used Python and Pandas to prepare the date field and calculate summary statistics.
3. I compared monthly and quarterly sales, customer groups and product categories.
4. I used charts to make the patterns easier to interpret.
5. I built a Streamlit dashboard so a viewer can explore the results using filters.

Be ready to explain that the dashboard shows descriptive patterns, not causal conclusions, and that the dataset has no individual product names or profit fields.
