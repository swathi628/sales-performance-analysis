import streamlit as st
import pandas as pd
import plotly.express as px

# Page Config
st.set_page_config(page_title="Sales KPI Dashboard", layout="wide")

st.title("📊 Sales KPI Analysis Dashboard")

# Upload File
uploaded_file = st.file_uploader("Upload Sales CSV File", type=["csv"])

if uploaded_file is not None:
    # Read Data
    df = pd.read_csv(uploaded_file)

    # Convert date column
    df["Order Date"] = pd.to_datetime(df["Order Date"])

    # Sidebar Filters
    st.sidebar.header("Filters")

    regions = st.sidebar.multiselect(
        "Select Region",
        options=df["Region"].unique(),
        default=df["Region"].unique()
    )

    categories = st.sidebar.multiselect(
        "Select Category",
        options=df["Category"].unique(),
        default=df["Category"].unique()
    )

    # Filter Data
    filtered_df = df[
        (df["Region"].isin(regions)) &
        (df["Category"].isin(categories))
    ]

    # KPI Calculations
    total_sales = filtered_df["Sales"].sum()
    total_profit = filtered_df["Profit"].sum()
    total_orders = len(filtered_df)
    total_quantity = filtered_df["Quantity"].sum()

    # KPI Cards
    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Sales", f"${total_sales:,.2f}")
    col2.metric("Total Profit", f"${total_profit:,.2f}")
    col3.metric("Total Orders", total_orders)
    col4.metric("Total Quantity", total_quantity)

    st.divider()

    # Sales Trend
    sales_trend = (
        filtered_df.groupby(filtered_df["Order Date"].dt.to_period("M"))
        ["Sales"]
        .sum()
        .reset_index()
    )

    sales_trend["Order Date"] = sales_trend["Order Date"].astype(str)

    fig1 = px.line(
        sales_trend,
        x="Order Date",
        y="Sales",
        title="Monthly Sales Trend",
        markers=True
    )

    st.plotly_chart(fig1, use_container_width=True)

    # Category Sales
    col5, col6 = st.columns(2)

    with col5:
        category_sales = (
            filtered_df.groupby("Category")["Sales"]
            .sum()
            .reset_index()
        )

        fig2 = px.bar(
            category_sales,
            x="Category",
            y="Sales",
            color="Category",
            title="Sales by Category"
        )

        st.plotly_chart(fig2, use_container_width=True)

    with col6:
        region_sales = (
            filtered_df.groupby("Region")["Sales"]
            .sum()
            .reset_index()
        )

        fig3 = px.pie(
            region_sales,
            names="Region",
            values="Sales",
            title="Region-wise Sales Distribution"
        )

        st.plotly_chart(fig3, use_container_width=True)

    # Data Table
    st.subheader("Sales Data")
    st.dataframe(filtered_df, use_container_width=True)

else:
    st.info("Please upload a sales CSV file to begin.")