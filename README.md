# Profit Leak Detection – Supply Chain

**Detect hidden profit leaks in retail stores by analyzing inventory, stockouts, and expired products.**

![Python](https://img.shields.io/badge/python-3.10-blue)
![Streamlit](https://img.shields.io/badge/streamlit-v1.30-orange)

---

## Overview

Retailers often lose millions yearly due to stockouts, overstocking, and expired inventory. This project provides a **data-driven dashboard** that identifies key supply chain inefficiencies, quantifies their impact, and suggests actionable recommendations to reduce losses and improve operational efficiency.  

> “You can’t fix what you can’t see.” This dashboard turns raw inventory and sales data into a clear picture of where revenue leaks occur.

---

## Problem Statement

Stores frequently face challenges like:  

- High stockouts leading to lost sales  
- Overstocked products increasing holding costs  
- Expired inventory creating unnecessary losses  
- Inefficient resource allocation due to lack of visibility  

These issues directly affect revenue, customer satisfaction, and operational efficiency. The goal was to **identify the top sources of profit loss and provide actionable insights**.

---

## Features

- **Stockout Analysis:** Identify products and stores most affected by stockouts.  
- **Overstock Risk:** Detect inventory items at risk of overstocking.  
- **Expired Inventory Tracking:** Highlight recurring expired products by store and product.  
- **Lost Revenue Estimation:** Quantify revenue losses due to stockouts and expiry.  
- **Interactive Dashboard:** Explore insights via filters, charts, and time-based analysis.  

---

## Methodology

1. **Data Loading & Cleaning:**  
   Historical sales and inventory data were loaded into Python for analysis.  

2. **Metric Computation:**  
   - Stockout rate per store and product  
   - Overstock risk  
   - Expired product frequency  
   - Lost revenue estimation  

3. **Visualization & Dashboard:**  
   Built an **interactive Streamlit app** to visualize key metrics and trends, making insights easily actionable.  

4. **Insights & Recommendations:**  
   Derived practical recommendations to improve inventory allocation, reduce losses, and optimize operations.

---

## Screenshots / Demo

**Daily Stockout Trend**  
![Daily Stockout](image/SS1.png)  
*Shows daily stockouts across all stores — peak days highlighted.*

**Overstock Risk Analysis**  
![Overstock Risk](image/SS2.png)  
*Highlights products at risk of overstocking and potential holding cost impact.*

**Expired Inventory Dashboard**  
![Expired Inventory](image/SS3.png)  
*Identifies recurring expired products by store and SKU.*

**Lost Revenue Heatmap**  
![Lost Revenue](image/SS4.png)  
*Visualizes revenue lost due to stockouts and expired products.*

---

## Key Insights

- **Stockouts:** Lagos stores experienced stockouts 3× more than other regions, causing estimated ₦750,000 in lost revenue monthly.  
- **Overstock Risk:** Certain products were overstocked by 15% on average, inflating holding costs.  
- **Expired Products:** Recurring expired items accounted for ₦500,000 annual loss in multiple stores.  
- **Time & Day Patterns:** Stockouts peaked on Fridays; weekends had lower activity but some stores showed weekend spikes, indicating inconsistent demand forecasting.  

---

## Recommendations

- **Optimize Inventory Allocation:** Focus on high-risk stores to prevent stockouts — could save ~₦2M/month in lost revenue.  
- **Reduce Expired Products:** Implement proactive monitoring — recover ~5% of annual revenue.  
- **Resource & Staffing Planning:** Align staff and stock replenishment with peak demand periods to improve efficiency.  
- **Predictive Monitoring:** Extend the dashboard to include alerts for high-risk products or stores.

---

## Technologies / Tools

- **Python:** Pandas, NumPy for data analysis  
- **Streamlit:** Interactive dashboard  
- **Matplotlib & Plotly:** Visualizations  
- **GitHub:** Version control  

---

## Installation & Setup

1. **Clone the repository:**

```bash
git clone https://github.com/your-username/profit-leak-detection-supply-chain.git
cd profit-leak-detection-supply-chain
