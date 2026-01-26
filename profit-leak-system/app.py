import streamlit as st

st.set_page_config(
    page_title="Profit Leak Detection System",
    layout="wide"
)

st.title("📦 Supply Chain Profit Leak Detection System")
st.caption("Stockouts • Expiry • Overstock • Revenue Leakage")

st.markdown("""
### What this system does:
- Detect lost revenue from stockouts
- Identify expired inventory losses
- Highlight overstock risk before expiry
- Compare store performance
- Generate business recommendations
""")
