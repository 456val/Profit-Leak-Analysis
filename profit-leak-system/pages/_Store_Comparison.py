import streamlit as st
import plotly.express as px
from utils.loader import load_data
from utils.filters import apply_global_filters, apply_inventory_filters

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

st.title("🏪 Store Performance Comparison")

# =======================
# LOAD DATA
# =======================
stock, inventory, expired, daily_sales = load_data()

# =======================
# APPLY FILTERS
# =======================
filtered_stock = apply_global_filters(stock)
filtered_inventory = apply_inventory_filters(inventory, filtered_stock)
filtered_expired = apply_inventory_filters(expired, filtered_stock)

# =======================
# CREATE METRICS
# =======================
filtered_stock["total_lost_units"] = (
    filtered_stock["lost_units_zero"] + filtered_stock["lost_units_negative"]
)
filtered_stock["total_lost_revenue"] = (
    filtered_stock["lost_revenue_zero"] + filtered_stock["lost_revenue_negative"]
)
filtered_stock["any_stockout"] = (
    (filtered_stock["Stockout0"] == 1) | (filtered_stock["negative_stock_out"] == 1)
).astype(int)

# =======================
# TRUE STOCKOUT DAYS PER STORE
# =======================
# Convert movement_date to date only (drop time)
filtered_stock['movement_day'] = filtered_stock['movement_date'].dt.date

# Daily stockout per store (1 day counted once even if multiple products/times)
daily_store_stockout = filtered_stock.groupby(
    ['store_id', 'movement_day'],
    as_index=False
)['any_stockout'].max()

# Aggregate stockout days per store
store_stockout = daily_store_stockout.groupby(
    'store_id',
    as_index=False
).agg(
    stockout_days=('any_stockout', 'sum'),      # total days with stockout
    total_days=('movement_day', 'nunique')      # total days observed
)

store_stockout['stockout_rate'] = store_stockout['stockout_days'] / store_stockout['total_days']

# =======================
# AGGREGATE OTHER METRICS PER STORE
# =======================
store_perf = filtered_stock.groupby(
    "store_id",
    as_index=False
).agg(
    lost_units=("total_lost_units", "sum"),
    lost_revenue=("total_lost_revenue", "sum")
)

# Merge stockout metrics
store_perf = store_perf.merge(store_stockout, on="store_id", how="left")

# Expired inventory loss per store
expired_store = filtered_expired.groupby(
    "store_id",
    as_index=False
)["financial_impact"].sum()
store_perf = store_perf.merge(expired_store, on="store_id", how="left")
store_perf["financial_impact"] = store_perf["financial_impact"].fillna(0)

# Convert store_id to string for color mapping
store_perf['store_id'] = store_perf['store_id'].astype(str)

# Map store_id to BRAND_COLORS
store_colors = {store: BRAND_COLORS[i % len(BRAND_COLORS)] for i, store in enumerate(store_perf['store_id'].unique())}

# =======================
# VISUALS WITH BRAND COLORS
# =======================
fig1 = px.bar(
    store_perf,
    x="store_id",
    y="lost_revenue",
    color="store_id",
    color_discrete_map=store_colors,
    title="Lost Revenue per Store",
    labels={"lost_revenue": "Lost Revenue (₦)", "store_id": "Store"}
)
fig1.update_layout(
    plot_bgcolor=BACKGROUND_COLOR,
    paper_bgcolor=BACKGROUND_COLOR,
    font_color=TEXT_COLOR,
    legend_title_text="Store"
)

fig2 = px.bar(
    store_perf,
    x="store_id",
    y="stockout_rate",
    color="store_id",
    color_discrete_map=store_colors,
    title="Stockout Rate per Store",
    labels={"stockout_rate": "Stockout Rate", "store_id": "Store"}
)
fig2.update_layout(
    plot_bgcolor=BACKGROUND_COLOR,
    paper_bgcolor=BACKGROUND_COLOR,
    font_color=TEXT_COLOR,
    legend_title_text="Store"
)

fig3 = px.bar(
    store_perf,
    x="store_id",
    y="financial_impact",
    color="store_id",
    color_discrete_map=store_colors,
    title="Expired Inventory Loss per Store",
    labels={"financial_impact": "Expired Loss (₦)", "store_id": "Store"}
)
fig3.update_layout(
    plot_bgcolor=BACKGROUND_COLOR,
    paper_bgcolor=BACKGROUND_COLOR,
    font_color=TEXT_COLOR,
    legend_title_text="Store"
)

st.plotly_chart(fig1, use_container_width=True)
st.plotly_chart(fig2, use_container_width=True)
st.plotly_chart(fig3, use_container_width=True)

# =======================
# RANKING TABLE
# =======================
st.markdown("### 📊 Store Risk Ranking")

store_perf["risk_score"] = (
    store_perf["stockout_rate"] * 0.4 +
    (store_perf["lost_revenue"] / store_perf["lost_revenue"].max()) * 0.4 +
    (store_perf["financial_impact"] / store_perf["financial_impact"].max()) * 0.2
)

store_perf = store_perf.sort_values("risk_score", ascending=False)
st.dataframe(store_perf, use_container_width=True)
