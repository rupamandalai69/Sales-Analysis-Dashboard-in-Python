import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import warnings
warnings.filterwarnings("ignore", message="missing ScriptRunContext!")


st.set_page_config(page_title="Sales Dashboard", layout="wide")

st.title("📊 Sales Analysis Dashboard")
st.markdown("### Excel Pivot Table → Python Streamlit Dashboard")


np.random.seed(42)
n = 5000

df = pd.DataFrame({
    "Order_Date": pd.date_range("2022-01-01", periods=n, freq="D"),
    "Region": np.random.choice(["East", "West", "North", "South"], n),
    "Category": np.random.choice(
        ["Furniture", "Technology", "Office Supplies"], n),
    "Sub_Category": np.random.choice(
        ["Chair", "Table", "Laptop", "Mobile", "Printer", "Pen"], n),
    "Sales": np.random.randint(500, 50000, n),
    "Quantity": np.random.randint(1, 10, n),
    "Discount": np.round(np.random.uniform(0, 0.3, n), 2)
})

df["Profit"] = df["Sales"] * (0.3 - df["Discount"])


st.sidebar.header("🔍 Filter Data")

region_filter = st.sidebar.multiselect(
    "Select Region",
    options=df["Region"].unique(),
    default=df["Region"].unique()
)

category_filter = st.sidebar.multiselect(
    "Select Category",
    options=df["Category"].unique(),
    default=df["Category"].unique()
)

filtered_df = df[
    (df["Region"].isin(region_filter)) &
    (df["Category"].isin(category_filter))
]




col1, col2, col3 = st.columns(3)

col1.metric("Total Sales", f"₹ {filtered_df['Sales'].sum():,.0f}")
col2.metric("Total Profit", f"₹ {filtered_df['Profit'].sum():,.0f}")
col3.metric("Total Orders", filtered_df.shape[0])


region_sales = (
    filtered_df.groupby("Region")["Sales"]
    .sum()
    .reset_index()
)

category_sales = (
    filtered_df.groupby("Category")["Sales"]
    .sum()
    .reset_index()
)

top_products = (
    filtered_df.groupby("Sub_Category")["Sales"]
    .sum()
    .reset_index()
    .sort_values(by="Sales", ascending=False)
)

monthly_sales = (
    filtered_df.groupby(filtered_df["Order_Date"].dt.to_period("M"))["Sales"]
    .sum()
    .reset_index()
)
monthly_sales["Order_Date"] = monthly_sales["Order_Date"].astype(str)


st.subheader("📍 Region-wise Sales")
fig1 = px.bar(region_sales, x="Region", y="Sales")
st.plotly_chart(fig1, use_container_width=True)

st.subheader("📦 Category-wise Sales")
fig2 = px.pie(category_sales, names="Category", values="Sales")
st.plotly_chart(fig2, use_container_width=True)

st.subheader("🔥 Top Selling Products")
fig3 = px.bar(top_products, x="Sub_Category", y="Sales")
st.plotly_chart(fig3, use_container_width=True)

st.subheader("📈 Monthly Sales Trend")
fig4 = px.line(monthly_sales, x="Order_Date", y="Sales")
st.plotly_chart(fig4, use_container_width=True)




st.subheader("📄 Raw Data")
st.dataframe(filtered_df)