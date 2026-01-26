import streamlit as st
import pandas as pd
import plotly.express as px
from utils.loader import load_data
from utils.filters import apply_global_filters

# =========================
# THEME COLORS
# =========================
BRAND_COLORS = [
    "#581C1C",
    "#8B2F2F",
    "#B84A4A",
    "#D97A7A",
    "#F2B6B6"
]
BACKGROUND_COLOR = "#FCEDEA"
TEXT_COLOR = "#3D0C02"

# =========================
# PAGE SETUP
# =========================
st.set_page_config(
    page_title="🚨 Stockout Analysis Dashboard",
    layout="wide"
)

st.title("🚨 Stockout Analysis Dashboard")

# =========================
# LOAD & FILTER DATA
# =========================
stock, inventory, expired, daily_sales = load_data()
filtered_stock = apply_global_filters(stock)

# =========================
# EXTRACT DATE FROM TIMESTAMP
# =========================
filtered_stock['movement_day'] = filtered_stock['movement_date'].dt.date

# =========================
# DEFINE ANY STOCKOUT
# =========================
filtered_stock["any_stockout"] = (
    (filtered_stock["Stockout0"] == 1) |
    (filtered_stock["negative_stock_out"] == 1)
).astype(int)

# =========================
# DAILY STOCKOUT FLAG PER STORE-DAY (COUNT UNIQUE DAYS ONLY)
# =========================
daily_store_stockout = filtered_stock.groupby(
    ['store_id', 'movement_day'],
    as_index=False
)['any_stockout'].max()  # 1 if any stockout happened that day

# =========================
# STOCKOUT RATE PER STORE
# =========================
store_stockout = daily_store_stockout.groupby(
    'store_id',
    as_index=False
).agg(
    stockout_days=('any_stockout', 'sum'),    # total days with stockout
    total_days=('movement_day', 'nunique')    # total unique days observed
)
store_stockout['stockout_rate'] = store_stockout['stockout_days'] / store_stockout['total_days']

# >>> Convert store_id to string for color mapping
store_stockout['store_id'] = store_stockout['store_id'].astype(str)

# Map store_id to BRAND_COLORS
store_colors = {store: BRAND_COLORS[i % len(BRAND_COLORS)] for i, store in enumerate(store_stockout['store_id'].unique())}

# Plot store stockout rate
fig1 = px.bar(
    store_stockout,
    x="store_id",
    y="stockout_rate",
    color="store_id",
    color_discrete_map=store_colors,
    title="Stockout Rate per Store"
)
fig1.update_layout(
    plot_bgcolor=BACKGROUND_COLOR,
    paper_bgcolor=BACKGROUND_COLOR,
    font_color=TEXT_COLOR,
    legend_title_text="Store"
)
st.plotly_chart(fig1, use_container_width=True)
st.dataframe(store_stockout, use_container_width=True)

# =========================
# LOST UNITS AND LOST REVENUE PER PRODUCT-STORE
# =========================
summary = filtered_stock.groupby(
    ['product_id', 'store_id'],
    as_index=False
).agg(
    lost_units_zero=('lost_units_zero', 'sum'),
    lost_units_negative=('lost_units_negative', 'sum'),
    lost_revenue_zero=('lost_revenue_zero', 'sum'),
    lost_revenue_negative=('lost_revenue_negative', 'sum')
)

summary['total_lost_units'] = summary['lost_units_zero'] + summary['lost_units_negative']
summary['total_lost_revenue'] = summary['lost_revenue_zero'] + summary['lost_revenue_negative']

# >>> Convert store_id to string for color mapping
summary['store_id'] = summary['store_id'].astype(str)

# Map store_id to colors for summary
summary_colors = {store: BRAND_COLORS[i % len(BRAND_COLORS)] for i, store in enumerate(summary['store_id'].unique())}

# Lost Units Negative
fig_neg = px.bar(
    summary,
    x="product_id",
    y="lost_units_negative",
    color="store_id",
    color_discrete_map=summary_colors,
    title="Lost Units Due to Negative Stockouts"
)
fig_neg.update_layout(
    plot_bgcolor=BACKGROUND_COLOR,
    paper_bgcolor=BACKGROUND_COLOR,
    font_color=TEXT_COLOR,
    legend_title_text="Store"
)
st.plotly_chart(fig_neg, use_container_width=True)

# Lost Units Zero
fig_zero = px.bar(
    summary,
    x="product_id",
    y="lost_units_zero",
    color="store_id",
    color_discrete_map=summary_colors,
    title="Lost Units Due to Zero Stockouts"
)
fig_zero.update_layout(
    plot_bgcolor=BACKGROUND_COLOR,
    paper_bgcolor=BACKGROUND_COLOR,
    font_color=TEXT_COLOR,
    legend_title_text="Store"
)
st.plotly_chart(fig_zero, use_container_width=True)

# Lost Revenue Negative
fig_rev_neg = px.bar(
    summary,
    x="product_id",
    y="lost_revenue_negative",
    color="store_id",
    color_discrete_map=summary_colors,
    title="Lost Revenue Due to Negative Stockouts"
)
fig_rev_neg.update_layout(
    plot_bgcolor=BACKGROUND_COLOR,
    paper_bgcolor=BACKGROUND_COLOR,
    font_color=TEXT_COLOR,
    legend_title_text="Store"
)
st.plotly_chart(fig_rev_neg, use_container_width=True)

# Lost Revenue Zero
fig_rev_zero = px.bar(
    summary,
    x="product_id",
    y="lost_revenue_zero",
    color="store_id",
    color_discrete_map=summary_colors,
    title="Lost Revenue Due to Zero Stockouts"
)
fig_rev_zero.update_layout(
    plot_bgcolor=BACKGROUND_COLOR,
    paper_bgcolor=BACKGROUND_COLOR,
    font_color=TEXT_COLOR,
    legend_title_text="Store"
)
st.plotly_chart(fig_rev_zero, use_container_width=True)

# Show summary table
st.dataframe(summary, use_container_width=True)

# =========================
# STOCKOUT TREND OVER TIME (MONTHLY)
# =========================
filtered_stock['Year'] = filtered_stock['movement_day'].apply(lambda x: x.year)
filtered_stock['Month'] = filtered_stock['movement_day'].apply(lambda x: x.month)

daily_stockout_time = filtered_stock.groupby(
    ['Year', 'Month', 'store_id', 'product_id', 'movement_day'],
    as_index=False
)['any_stockout'].max()

time_stockout = daily_stockout_time.groupby(
    ['Year', 'Month'],
    as_index=False
).agg(
    stockout_days=('any_stockout', 'sum'),
    total_days=('movement_day', 'nunique')
)
time_stockout['stockout_rate'] = time_stockout['stockout_days'] / time_stockout['total_days']

# >>> Convert Year to string for color mapping
time_stockout['Year'] = time_stockout['Year'].astype(str)

# Map years to colors
year_colors = {year: BRAND_COLORS[i % len(BRAND_COLORS)] for i, year in enumerate(time_stockout['Year'].unique())}

fig_trend = px.line(
    time_stockout,
    x="Month",
    y="stockout_rate",
    color="Year",
    color_discrete_map=year_colors,
    title="Monthly Stockout Rate Trend",
    markers=True
)
fig_trend.update_layout(
    plot_bgcolor=BACKGROUND_COLOR,
    paper_bgcolor=BACKGROUND_COLOR,
    font_color=TEXT_COLOR,
    legend_title_text="Year"
)
st.plotly_chart(fig_trend, use_container_width=True)
st.dataframe(time_stockout, use_container_width=True)
