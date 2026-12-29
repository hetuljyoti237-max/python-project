import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(
    page_title="Superstore Sales Dashboard",
    page_icon="📊",
    layout="wide"
)

df = pd.read_excel(
    "Ecommerce Sales Analysis.xlsx",
    sheet_name="Data",
    engine="openpyxl"
)

df["Order Date"] = pd.to_datetime(df["Order Date"])
df["Year"] = df["Order Date"].dt.year
df["Month"] = df["Order Date"].dt.month
df["Month Name"] = df["Order Date"].dt.strftime("%b")
df["Year-Month"] = df["Order Date"].dt.to_period("M").astype(str)


st.title("📊 Superstore Sales Dashboard")
st.write("Interactive analysis of sales, profit, customers, products and regions.")

st.sidebar.title("🔎 Filters")

years = sorted(df["Year"].unique())
selected_years = st.sidebar.multiselect(
    "Select Year",
    years,
    default=years
)

regions = sorted(df["Region"].unique())
selected_regions = st.sidebar.multiselect(
    "Select Region",
    regions,
    default=regions
)

categories = sorted(df["Category"].unique())
selected_categories = st.sidebar.multiselect(
    "Select Category",
    categories,
    default=categories
)

subcategories = sorted(df["Sub-Category"].unique())
selected_subcategories = st.sidebar.multiselect(
    "Select Sub-Category",
    subcategories,
    default=subcategories
)

segments = sorted(df["Segment"].unique())
selected_segments = st.sidebar.multiselect(
    "Select Segment",
    segments,
    default=segments
)

ship_modes = sorted(df["Ship Mode"].unique())
selected_ship_modes = st.sidebar.multiselect(
    "Select Ship Mode",
    ship_modes,
    default=ship_modes
)


df_selection = df[
    df["Year"].isin(selected_years)
    & df["Region"].isin(selected_regions)
    & df["Category"].isin(selected_categories)
    & df["Sub-Category"].isin(selected_subcategories)
    & df["Segment"].isin(selected_segments)
    & df["Ship Mode"].isin(selected_ship_modes)
].copy()


total_sales = df_selection["Sales"].sum()
total_profit = df_selection["Profit"].sum()
total_quantity = df_selection["Quantity"].sum()
total_orders = df_selection["Order ID"].nunique()

profit_margin = (
    total_profit / total_sales * 100
    if total_sales > 0
    else 0
)


col1, col2, col3, col4, col5 = st.columns(5)

with col1:
    st.metric("Total Sales", f"${total_sales:,.0f}")

with col2:
    st.metric("Total Profit", f"${total_profit:,.0f}")

with col3:
    st.metric("Total Orders", f"{total_orders:,}")

with col4:
    st.metric("Units Sold", f"{total_quantity:,}")

with col5:
    st.metric("Profit Margin", f"{profit_margin:.2f}%")


st.divider()

st.header("📈 Sales & Profit Trend")

monthly_data = (
    df_selection
    .groupby("Year-Month")
    .agg(
        Sales=("Sales", "sum"),
        Profit=("Profit", "sum")
    )
    .reset_index()
)

fig_trend = px.line(
    monthly_data,
    x="Year-Month",
    y=["Sales", "Profit"],
    markers=True,
    title="Monthly Sales and Profit"
)

fig_trend.update_layout(
    xaxis_title="Month",
    yaxis_title="Amount ($)",
    hovermode="x unified"
)

st.plotly_chart(fig_trend, use_container_width=True)


st.divider()

col1, col2 = st.columns(2)

with col1:
    st.subheader("🏷️ Sales by Category")

    category_sales = (
        df_selection
        .groupby("Category")["Sales"]
        .sum()
        .reset_index()
        .sort_values("Sales", ascending=False)
    )

    fig_category = px.bar(
        category_sales,
        x="Category",
        y="Sales",
        text="Sales",
        title="Sales by Category"
    )

    fig_category.update_traces(
        texttemplate="$%{text:,.0f}",
        textposition="outside"
    )

    st.plotly_chart(fig_category, use_container_width=True)


with col2:
    st.subheader("💰 Profit by Category")

    category_profit = (
        df_selection
        .groupby("Category")["Profit"]
        .sum()
        .reset_index()
        .sort_values("Profit", ascending=False)
    )

    fig_profit_category = px.bar(
        category_profit,
        x="Category",
        y="Profit",
        text="Profit",
        title="Profit by Category"
    )

    fig_profit_category.update_traces(
        texttemplate="$%{text:,.0f}",
        textposition="outside"
    )

    st.plotly_chart(fig_profit_category, use_container_width=True)


st.divider()

col1, col2 = st.columns(2)

with col1:
    st.subheader("🌎 Sales by Region")

    region_sales = (
        df_selection
        .groupby("Region")["Sales"]
        .sum()
        .reset_index()
        .sort_values("Sales", ascending=False)
    )

    fig_region = px.bar(
        region_sales,
        x="Region",
        y="Sales",
        text="Sales",
        title="Sales by Region"
    )

    fig_region.update_traces(
        texttemplate="$%{text:,.0f}",
        textposition="outside"
    )

    st.plotly_chart(fig_region, use_container_width=True)


with col2:
    st.subheader("💵 Profit by Region")

    region_profit = (
        df_selection
        .groupby("Region")["Profit"]
        .sum()
        .reset_index()
        .sort_values("Profit", ascending=False)
    )

    fig_region_profit = px.bar(
        region_profit,
        x="Region",
        y="Profit",
        text="Profit",
        title="Profit by Region"
    )

    fig_region_profit.update_traces(
        texttemplate="$%{text:,.0f}",
        textposition="outside"
    )

    st.plotly_chart(fig_region_profit, use_container_width=True)


st.divider()

st.header("📦 Sub-Category Performance")

subcategory_data = (
    df_selection
    .groupby("Sub-Category")
    .agg(
        Sales=("Sales", "sum"),
        Profit=("Profit", "sum"),
        Quantity=("Quantity", "sum")
    )
    .reset_index()
    .sort_values("Profit")
)

fig_subcategory = px.bar(
    subcategory_data,
    x="Profit",
    y="Sub-Category",
    orientation="h",
    text="Profit",
    title="Profit by Sub-Category"
)

fig_subcategory.update_traces(
    texttemplate="$%{text:,.0f}",
    textposition="outside"
)

st.plotly_chart(fig_subcategory, use_container_width=True)


st.divider()

col1, col2 = st.columns(2)

with col1:
    st.subheader("👥 Sales by Customer Segment")

    segment_sales = (
        df_selection
        .groupby("Segment")["Sales"]
        .sum()
        .reset_index()
    )

    fig_segment = px.pie(
        segment_sales,
        names="Segment",
        values="Sales",
        hole=0.4,
        title="Sales Distribution by Segment"
    )

    st.plotly_chart(fig_segment, use_container_width=True)


with col2:
    st.subheader("💰 Profit by Customer Segment")

    segment_profit = (
        df_selection
        .groupby("Segment")["Profit"]
        .sum()
        .reset_index()
    )

    fig_segment_profit = px.bar(
        segment_profit,
        x="Segment",
        y="Profit",
        text="Profit",
        title="Profit by Segment"
    )

    fig_segment_profit.update_traces(
        texttemplate="$%{text:,.0f}",
        textposition="outside"
    )

    st.plotly_chart(fig_segment_profit, use_container_width=True)


st.divider()

st.header("🚚 Shipping Analysis")

ship_data = (
    df_selection
    .groupby("Ship Mode")
    .agg(
        Sales=("Sales", "sum"),
        Profit=("Profit", "sum"),
        Orders=("Order ID", "nunique")
    )
    .reset_index()
)

col1, col2 = st.columns(2)

with col1:
    fig_ship_sales = px.pie(
        ship_data,
        names="Ship Mode",
        values="Sales",
        hole=0.4,
        title="Sales by Ship Mode"
    )

    st.plotly_chart(fig_ship_sales, use_container_width=True)

with col2:
    fig_ship_profit = px.bar(
        ship_data,
        x="Ship Mode",
        y="Profit",
        text="Profit",
        title="Profit by Ship Mode"
    )

    fig_ship_profit.update_traces(
        texttemplate="$%{text:,.0f}",
        textposition="outside"
    )

    st.plotly_chart(fig_ship_profit, use_container_width=True)


st.divider()

st.header("💸 Discount vs Profit")

fig_discount = px.scatter(
    df_selection,
    x="Discount",
    y="Profit",
    size="Sales",
    color="Category",
    hover_data=[
        "Product Name",
        "Sub-Category",
        "Region",
        "Segment",
        "Sales",
        "Quantity"
    ],
    title="Relationship Between Discount and Profit"
)

st.plotly_chart(fig_discount, use_container_width=True)


st.divider()

st.header("🏆 Top 10 Products by Sales")

top_products = (
    df_selection
    .groupby("Product Name")
    .agg(
        Sales=("Sales", "sum"),
        Profit=("Profit", "sum"),
        Quantity=("Quantity", "sum")
    )
    .reset_index()
    .sort_values("Sales", ascending=False)
    .head(10)
)

fig_top_products = px.bar(
    top_products.sort_values("Sales"),
    x="Sales",
    y="Product Name",
    orientation="h",
    text="Sales",
    color="Profit",
    title="Top 10 Products"
)

fig_top_products.update_traces(
    texttemplate="$%{text:,.0f}",
    textposition="outside"
)

st.plotly_chart(fig_top_products, use_container_width=True)


st.divider()

st.header("⚠️ Bottom 10 Products by Profit")

bottom_products = (
    df_selection
    .groupby("Product Name")
    .agg(
        Sales=("Sales", "sum"),
        Profit=("Profit", "sum"),
        Quantity=("Quantity", "sum")
    )
    .reset_index()
    .sort_values("Profit")
    .head(10)
)

fig_bottom_products = px.bar(
    bottom_products.sort_values("Profit"),
    x="Profit",
    y="Product Name",
    orientation="h",
    text="Profit",
    title="Bottom 10 Products by Profit"
)

fig_bottom_products.update_traces(
    texttemplate="$%{text:,.0f}",
    textposition="outside"
)

st.plotly_chart(fig_bottom_products, use_container_width=True)


