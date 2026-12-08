from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

# Keep the page setup at the top so the dashboard uses the full browser width.
st.set_page_config(
    page_title="Retail Sales Dashboard",
    page_icon="📊",
    layout="wide",
)

DATA_FILE = Path(__file__).parent / "retail_sales_dataset.csv"
AGE_ORDER = ["18–25", "26–35", "36–45", "46–55", "56+"]


@st.cache_data
def load_data(file_path: str) -> pd.DataFrame:
    """Read the transaction file and prepare fields used by the dashboard."""
    data = pd.read_csv(file_path)
    data["Date"] = pd.to_datetime(data["Date"], errors="coerce")
    data["Age Group"] = pd.cut(
        data["Age"],
        bins=[0, 25, 35, 45, 55, 100],
        labels=AGE_ORDER,
        right=True,
    )
    data["Month"] = data["Date"].dt.to_period("M").astype(str)
    data["Quarter"] = data["Date"].dt.to_period("Q").astype(str)
    return data


def format_number(value: float) -> str:
    """Format source values without assuming a currency."""
    return f"{value:,.0f}"


st.title("Retail Sales Dashboard")
st.caption(
    "A transaction-level view of sales trends, customer segments and "
    "category performance | Oasis Infobyte · Data Analytics"
)

if not DATA_FILE.exists():
    st.error(
        "The dataset file was not found. Keep retail_sales_dataset.csv "
        "in the same folder as app.py."
    )
    st.stop()

df = load_data(str(DATA_FILE))

# Sidebar filters are applied together so every chart and KPI uses the same selection.
st.sidebar.header("Explore the data")
min_date = df["Date"].min().date()
max_date = df["Date"].max().date()
date_range = st.sidebar.date_input(
    "Transaction date range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date,
)

if isinstance(date_range, tuple) and len(date_range) == 2:
    start_date, end_date = date_range
else:
    start_date, end_date = min_date, max_date

categories = sorted(df["Product Category"].dropna().unique().tolist())
selected_categories = st.sidebar.multiselect(
    "Product category",
    options=categories,
    default=categories,
)

genders = sorted(df["Gender"].dropna().unique().tolist())
selected_genders = st.sidebar.multiselect(
    "Gender",
    options=genders,
    default=genders,
)

age_groups = [group for group in AGE_ORDER if group in df["Age Group"].astype(str).unique()]
selected_ages = st.sidebar.multiselect(
    "Customer age group",
    options=age_groups,
    default=age_groups,
)

filtered = df[
    df["Date"].dt.date.between(start_date, end_date)
    & df["Product Category"].isin(selected_categories)
    & df["Gender"].isin(selected_genders)
    & df["Age Group"].astype(str).isin(selected_ages)
].copy()

st.sidebar.caption(
    "All figures respond to the filters above. Values are shown in the "
    "dataset's source units; no currency is specified."
)

if filtered.empty:
    st.warning("No transactions match the selected filters. Try widening your selection.")
    st.stop()

# KPI row
total_sales = filtered["Total Amount"].sum()
transaction_count = filtered["Transaction ID"].nunique()
units_sold = filtered["Quantity"].sum()
average_transaction = filtered["Total Amount"].mean()

kpi_cols = st.columns(4)
kpi_cols[0].metric("Total sales", format_number(total_sales))
kpi_cols[1].metric("Transactions", f"{transaction_count:,}")
kpi_cols[2].metric("Units sold", f"{units_sold:,}")
kpi_cols[3].metric("Average transaction", format_number(average_transaction))

st.divider()

# Trend and category comparison
left, right = st.columns((1.5, 1))
with left:
    st.subheader("Sales over time")
    monthly = (
        filtered.assign(Month=filtered["Date"].dt.to_period("M").astype(str))
        .groupby("Month", as_index=False)["Total Amount"]
        .sum()
        .sort_values("Month")
    )
    monthly_chart = px.line(
        monthly,
        x="Month",
        y="Total Amount",
        markers=True,
        labels={"Month": "Month", "Total Amount": "Sales"},
    )
    monthly_chart.update_layout(margin=dict(l=10, r=10, t=20, b=10), height=340)
    st.plotly_chart(monthly_chart, use_container_width=True)

with right:
    st.subheader("Sales by category")
    category_sales = (
        filtered.groupby("Product Category", as_index=False)["Total Amount"]
        .sum()
        .sort_values("Total Amount", ascending=False)
    )
    category_chart = px.bar(
        category_sales,
        x="Product Category",
        y="Total Amount",
        color="Product Category",
        labels={"Total Amount": "Sales", "Product Category": "Category"},
    )
    category_chart.update_layout(
        showlegend=False, margin=dict(l=10, r=10, t=20, b=10), height=340
    )
    st.plotly_chart(category_chart, use_container_width=True)

# Customer profile
st.subheader("Customer profile")
profile_left, profile_right = st.columns(2)

with profile_left:
    gender_summary = (
        filtered["Gender"].value_counts().rename_axis("Gender").reset_index(name="Transactions")
    )
    gender_chart = px.pie(
        gender_summary,
        names="Gender",
        values="Transactions",
        hole=0.48,
        title="Transaction split by gender",
    )
    gender_chart.update_layout(margin=dict(l=10, r=10, t=45, b=10), height=330)
    st.plotly_chart(gender_chart, use_container_width=True)

with profile_right:
    age_summary = (
        filtered.groupby("Age Group", observed=False)
        .agg(
            Transactions=("Transaction ID", "nunique"),
            Average_transaction=("Total Amount", "mean"),
        )
        .reset_index()
    )
    age_summary["Age Group"] = age_summary["Age Group"].astype(str)
    age_summary = age_summary[age_summary["Age Group"].isin(AGE_ORDER)]
    age_summary["Age Group"] = pd.Categorical(
        age_summary["Age Group"], categories=AGE_ORDER, ordered=True
    )
    age_summary = age_summary.sort_values("Age Group")
    age_chart = px.bar(
        age_summary,
        x="Age Group",
        y="Average_transaction",
        labels={
            "Age Group": "Age group",
            "Average_transaction": "Average transaction",
        },
        title="Average transaction by age group",
    )
    age_chart.update_layout(margin=dict(l=10, r=10, t=45, b=10), height=330)
    st.plotly_chart(age_chart, use_container_width=True)

# Category detail table
st.subheader("Category performance")
category_detail = (
    filtered.groupby("Product Category")
    .agg(
        Transactions=("Transaction ID", "nunique"),
        Units_sold=("Quantity", "sum"),
        Sales=("Total Amount", "sum"),
        Average_transaction=("Total Amount", "mean"),
    )
    .sort_values("Sales", ascending=False)
    .reset_index()
)
category_detail = category_detail.rename(
    columns={
        "Product Category": "Category",
        "Units_sold": "Units sold",
        "Average_transaction": "Average transaction",
    }
)
st.dataframe(
    category_detail.style.format(
        {
            "Transactions": "{:,.0f}",
            "Units sold": "{:,.0f}",
            "Sales": "{:,.0f}",
            "Average transaction": "{:,.2f}",
        }
    ),
    use_container_width=True,
    hide_index=True,
)

# A short, filter-aware observation makes the dashboard useful as a presentation aid.
top_category = category_detail.iloc[0]
top_month = monthly.loc[monthly["Total Amount"].idxmax()]
st.subheader("Quick read")
insight_cols = st.columns(2)
insight_cols[0].info(
    f"**Leading category:** {top_category['Category']} records the highest sales "
    f"({format_number(top_category['Sales'])}) in the current selection."
)
insight_cols[1].info(
    f"**Strongest month in selection:** {top_month['Month']} with "
    f"{format_number(top_month['Total Amount'])} in sales."
)

with st.expander("View filtered transaction records"):
    st.dataframe(filtered.sort_values("Date", ascending=False), use_container_width=True, hide_index=True)

csv_data = filtered.to_csv(index=False).encode("utf-8")
st.download_button(
    "Download filtered data (CSV)",
    data=csv_data,
    file_name="retail_sales_filtered.csv",
    mime="text/csv",
)

st.caption(
    "Data note: the file contains 1,000 transactions, three product categories, "
    "and no individual product names, costs, discounts, channels or store locations. "
    "January 2024 contains only two transactions and is a partial month."
)
