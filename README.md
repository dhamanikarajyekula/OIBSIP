# OIBSIP Project 3 – Data Cleaning and Preprocessing

## Objective
Demonstrate professional data-cleaning skills by transforming a deliberately messy customer-orders workbook into a documented, analysis-ready dataset.

## Tech stack
- Python
- pandas
- NumPy
- Jupyter Notebook
- Matplotlib

## Project structure
```text
DataAnalytics-L1-DataCleaning/
├── data/
│   └── dirty_customer_orders.xlsx
├── output/
│   └── cleaned_customer_orders.csv
├── reports/
│   ├── before_after_quality_summary.csv
│   ├── cleaning_decision_log.csv
│   ├── final_dtype_report.csv
│   ├── final_missing_values_report.csv
│   ├── initial_missing_values_report.csv
│   └── iqr_outliers_retained.csv
├── Customer_Data_Quality_Dashboard_Professional.html\n├── Data_Cleaning_and_Preprocessing.ipynb
├── README.md
└── requirements.txt
```

## Interactive dashboard\nOpen `Customer_Data_Quality_Dashboard_Professional.html` in a modern browser. The dashboard uses an editorial data-audit layout with quality KPIs, before/after comparison, country/category composition, documented cleaning decisions, searchable records, filters and filtered CSV export. Chart.js is loaded from a CDN, so an internet connection is required for charts.\n\n## How to run
1. Install Python 3.10+ and Jupyter.
2. Install dependencies: `pip install -r requirements.txt`
3. Open `Data_Cleaning_and_Preprocessing.ipynb` in Jupyter Notebook or JupyterLab.
4. Run all cells from top to bottom from the project root folder.

The notebook reads `data/dirty_customer_orders.xlsx` and writes outputs to `output/` and `reports/`.

## Data-quality findings
- Raw worksheet: 155 rows × 8 columns.
- 5 fully blank rows and 1 embedded repeated header row were identified.
- 7 exact duplicate data rows were removed after excluding structural artefacts.
- Final cleaned dataset: 142 rows × 9 columns (the ninth field is an IQR outlier flag).
- Remaining missing values: 13 Email, 3 Phone, 30 OrderAmount.
- 5 low-end OrderAmount outliers were flagged and retained.

## Cleaning decisions
- Fully blank rows and the embedded repeated header were removed.
- Exact duplicate rows were removed; CustomerID alone was not used to deduplicate because a customer may have multiple records.
- Text values were trimmed and standardised.
- Country and category aliases were mapped to canonical labels.
- Dates were parsed to datetime.
- Monetary strings were converted to nullable numeric values. Parentheses were interpreted as negative values.
- Missing email and phone values were retained because contact details cannot be inferred safely.
- Missing order amounts were retained because imputing them would fabricate financial transactions.
- IQR outliers were retained and flagged because negative values may represent credits/refunds; no business context was available to justify deleting or capping them.
- CustomerID and Phone are stored as strings; SignupDate as datetime; OrderAmount as nullable float.

## Validation summary
See `reports/before_after_quality_summary.csv` for the before/after comparison and the other report files for field-level evidence.

## Important limitation
The dataset does not contain an order-type or refund-status field. Negative amounts are therefore interpreted as possible credits/refunds, not confirmed refunds. Date parsing uses month-first interpretation for ambiguous numeric dates based on the source's unambiguous month-first examples.
