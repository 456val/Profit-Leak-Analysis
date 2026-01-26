import pandas as pd

import streamlit as st
import plotly.express as px
import pandas as pd
from utils.loader import load_data
from utils.filters import apply_global_filters, apply_inventory_filters

BRAND_COLORS = [
    "#581C1C",
    "#8B2F2F",
    "#B84A4A",
    "#D97A7A",
    "#F2B6B6"
]


st.title("⏳ Expiry & Waste Analysis Dashboard")

# =========================
# LOAD DATA
# =========================
stock, inventory, expired, daily_sales = load_data()

# =========================
# GLOBAL FILTERS (PRODUCT & STORE)
# =========================
filtered_stock = apply_global_filters(stock)
filtered_inventory = apply_inventory_filters(inventory, filtered_stock)

# =========================
# ENSURE 'expiry_date' IS DATETIME
# =========================
filtered_inventory['expiry_date'] = pd.to_datetime(
    filtered_inventory['expiry_date'], errors='coerce'
)

# =========================
# CALCULATE DAYS TO EXPIRY
# =========================
today = pd.Timestamp('2025-06-01')
filtered_inventory['days_to_expiry'] = (
    filtered_inventory['expiry_date'] - today
).dt.days

# =========================
# ADD EXPIRY STATUS
# =========================
filtered_inventory['expiry_status'] = pd.cut(
    filtered_inventory['days_to_expiry'],
    bins=[-float('inf'), 0, 7, 30, float('inf')],
    labels=['Expired', 'Close Expiry', 'Near Expiry', 'Safe']
)

# =========================
# CALCULATE FINANCIAL IMPACT
# =========================
filtered_inventory['financial_impact'] = (
    filtered_inventory['quantity_on_hand'] * filtered_inventory['sell_price']
)

# =========================
# STREAMLIT MULTISELECT FILTERS
# =========================
# Expiry status filter
status_options = filtered_inventory['expiry_status'].dropna().unique().tolist()
selected_status = st.multiselect(
    "Select Expiry Status",
    options=status_options,
    default=status_options
)


# =========================
# APPLY FILTERS
# =========================
filtered_inventory_status = filtered_inventory[
    (filtered_inventory['expiry_status'].isin(selected_status)) ]

# =========================
# EXPIRY LOSS VISUALIZATION
# =========================
fig = px.bar(
    filtered_inventory_status,
    x="product_id",
    y="financial_impact",
    color="expiry_status",
    facet_col="location",        # optional: split per store/location
    title="Inventory Financial Impact by Expiry Status",
    color_discrete_sequence=BRAND_COLORS,
    labels={
        "product_id": "Product",
        "financial_impact": "Loss Value (₦)",
        "expiry_status": "Expiry Status",
        "location": "Store"
    }
)
fig.update_layout(
    plot_bgcolor="#FCEDEA",
    paper_bgcolor="#FCEDEA",
    font_color="#3D0C02"
)
st.plotly_chart(fig, use_container_width=True)

# =========================
# SHOW DATA TABLE
# =========================
st.subheader("Filtered Inventory Data")
st.dataframe(filtered_inventory_status, use_container_width=True)
