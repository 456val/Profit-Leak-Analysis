import streamlit as st
import plotly.express as px
from utils.loader import load_data
from utils.filters import apply_global_filters, apply_inventory_filters
import pandas as pd

st.set_page_config(
    page_title="📦 Overstock Risk",
    layout="wide"
)

st.title("📦 Overstock Risk Dashboard")

# =========================
# LOAD DATA
# =========================
stock, inventory, expired, daily_sales = load_data()

# =========================
# APPLY GLOBAL FILTERS
# =========================
filtered_stock = apply_global_filters(stock)
filtered_inventory = apply_inventory_filters(inventory, filtered_stock)

# =========================
# FILTER OVERSTOCK ITEMS
# =========================
overstock = filtered_inventory[filtered_inventory["overstock_flag"] == 1]

# Make sure 'location' is string type
overstock['location'] = overstock['location'].astype(str)

# =========================
# DEFINE THEME COLORS
# =========================
BRAND_COLORS = [
    "#581C1C",  # dark wine
    "#8B2F2F",  # medium wine
    "#B84A4A",  # rose wine
    "#D97A7A",  # soft pink
    "#F2B6B6"   # light pink
]

# Map colors to locations
unique_locations = overstock['location'].unique()
location_colors = {loc: BRAND_COLORS[i % len(BRAND_COLORS)] for i, loc in enumerate(unique_locations)}

# =========================
# PLOT BAR CHART
# =========================
fig = px.bar(
    overstock,
    x="product_id",
    y="overstock_risk",
    color="location",
    color_discrete_map=location_colors,
    title="Overstock Risk Before Expiry",
    labels={
        "product_id": "Product",
        "overstock_risk": "Overstock Risk Units",
        "location": "Store"
    }
)

# Apply app theme colors to chart background and font
fig.update_layout(
    plot_bgcolor="#FCEDEA",    # chart inside background
    paper_bgcolor="#FCEDEA",   # chart outside background
    font_color="#3D0C02",      # text color
    legend_title_text="Store Locations"
)

st.plotly_chart(fig, use_container_width=True)

# =========================
# SHOW DATA TABLE
# =========================
st.subheader("Filtered Overstock Inventory")
st.dataframe(overstock, use_container_width=True)
