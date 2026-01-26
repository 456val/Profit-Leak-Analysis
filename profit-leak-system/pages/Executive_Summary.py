import streamlit as st
from utils.loader import load_data
from utils.filters import apply_global_filters, apply_inventory_filters

st.markdown("""
<style>
.insight-box {
    background-color: #FCEDEA;
    border-left: 6px solid #581C1C;
    padding: 18px 20px;
    border-radius: 12px;
    margin: 12px 0px;
    color: #3D0C02;
    font-size: 16px;
    width: 100%;
    display: block;
    box-sizing: border-box;
}
</style>
""", unsafe_allow_html=True)

BRAND_COLORS = [
    "#581C1C",
    "#8B2F2F",
    "#B84A4A",
    "#D97A7A",
    "#F2B6B6"
]



st.title("📊 Executive Summary")

# =====================
# LOAD DATA
# =====================
stock, inventory, expired, daily_sales = load_data()

# =====================
# APPLY FILTERS
# =====================
filtered_stock = apply_global_filters(stock)
filtered_inventory = apply_inventory_filters(inventory, filtered_stock)
filtered_expired = apply_inventory_filters(expired, filtered_stock)

# =====================
# CREATE CORE METRICS
# =====================

# total lost units
filtered_stock["total_lost_units"] = (
    filtered_stock["lost_units_zero"] +
    filtered_stock["lost_units_negative"]
)

# total lost revenue
filtered_stock["total_lost_revenue"] = (
    filtered_stock["lost_revenue_zero"] +
    filtered_stock["lost_revenue_negative"]
)

# stockout flag
filtered_stock["any_stockout"] = (
    (filtered_stock["Stockout0"] == 1) |
    (filtered_stock["negative_stock_out"] == 1)
).astype(int)

# =====================
# KPIs
# =====================
total_lost_revenue = filtered_stock["total_lost_revenue"].sum()
total_lost_units = filtered_stock["total_lost_units"].sum()

stockout_days = filtered_stock["any_stockout"].sum()
total_days = filtered_stock["movement_date"].nunique()

stockout_rate = (
    stockout_days / total_days if total_days > 0 else 0
)

expired_loss = filtered_expired["financial_impact"].sum()

overstock_units = filtered_inventory[
    filtered_inventory["overstock_flag"] == 1
]["overstock_risk"].sum()

# =====================
# DISPLAY KPIs
# =====================
col1, col2, col3, col4, col5 = st.columns(5)

col1.metric("💸 Lost Revenue", f"₦{total_lost_revenue:,.0f}")
col2.metric("📉 Lost Units", f"{int(total_lost_units):,}")
col3.metric("🚨 Stockout Rate", f"{stockout_rate:.1%}")
col4.metric("⏰ Expired Loss", f"₦{expired_loss:,.0f}")
col5.metric("📦 Overstock Risk Units", f"{int(overstock_units):,}")

# =====================
# EXECUTIVE INSIGHT
# =====================
st.markdown("### 🧠 Key Business Insight")

if stockout_rate > 0.15:
    st.markdown("""
    <div class="insight-box">
    <strong>Stockout Risk</strong><br>
    High stockout rate detected. Replenishment frequency should be increased for affected products and stores.
    </div>
    """, unsafe_allow_html=True)

if expired_loss > 0:
    st.markdown("""
    <div class="insight-box">
    <strong>Expiry Loss</strong><br>
    Expired inventory is causing financial loss. Inventory rotation and inter-store transfers are recommended.
    </div>
    """, unsafe_allow_html=True)

if overstock_units > 0:
    st.markdown("""
    <div class="insight-box">
    <strong>Overstock Risk</strong><br>
    Overstock risk exists for some products. Adjust future purchase quantities to avoid waste.
    </div>
    """, unsafe_allow_html=True)

if stockout_rate <= 0.15 and expired_loss == 0:
    st.markdown("""
    <div class="insight-box">
    <strong>Healthy Inventory</strong><br>
    Inventory performance is stable. Current replenishment strategy is effective.
    </div>
    """, unsafe_allow_html=True)
