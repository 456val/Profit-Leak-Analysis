import streamlit as st
import pandas as pd

def apply_global_filters(stock):

    stock["movement_date"] = pd.to_datetime(stock["movement_date"])

    stock["Year"] = stock["movement_date"].dt.year
    stock["Month"] = stock["movement_date"].dt.month

    st.sidebar.header("🔍 Global Filters")

    year = st.sidebar.multiselect(
        "Select Year",
        sorted(stock["Year"].unique()),
        default=sorted(stock["Year"].unique())
    )

    month = st.sidebar.multiselect(
        "Select Month",
        sorted(stock["Month"].unique()),
        default=sorted(stock["Month"].unique())
    )

    product = st.sidebar.multiselect(
        "Select Product",
        sorted(stock["product_id"].unique()),
        default=sorted(stock["product_id"].unique())
    )

    store = st.sidebar.multiselect(
        "Select Store",
        sorted(stock["store_id"].unique()),
        default=sorted(stock["store_id"].unique())
    )

    filtered_stock = stock[
        (stock["Year"].isin(year)) &
        (stock["Month"].isin(month)) &
        (stock["product_id"].isin(product)) &
        (stock["store_id"].isin(store))
    ]

    return filtered_stock
def apply_inventory_filters(inventory, filtered_stock):

    inventory = inventory.copy()

    # get selected products & stores from filtered stock
    selected_products = filtered_stock["product_id"].unique()
    selected_stores = filtered_stock["store_id"].unique()

    inventory_filtered = inventory[
        (inventory["product_id"].isin(selected_products)) &
        (inventory["store_id"].isin(selected_stores))
    ]

    return inventory_filtered
