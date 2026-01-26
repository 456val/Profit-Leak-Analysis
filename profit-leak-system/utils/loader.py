import pandas as pd
import streamlit as st

@st.cache_data
def load_data():
    stock = pd.read_csv("data/Final_stock_movements.csv")
    inventory = pd.read_csv("data/final_inventory_file.csv")
    expired = pd.read_csv("data/expired_inventory.csv")
    daily_sales = pd.read_csv("data/daily_sales.csv")

    return stock, inventory, expired, daily_sales
