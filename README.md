### Profit Leak Detection – Supply Chain

**Detect hidden profit leaks in retail stores by analyzing inventory, stockouts, and expired products.**

![Python](https://img.shields.io/badge/python-3.10-blue)
![Streamlit](https://img.shields.io/badge/streamlit-v1.30-orange)

### Overview

Retailers often lose millions yearly due to stockouts, overstocking, and expired inventory. This project provides a **data-driven dashboard** that identifies key supply chain inefficiencies, quantifies their impact, and suggests actionable recommendations to reduce losses and improve operational efficiency.  

> “You can’t fix what you can’t see.” This dashboard turns raw inventory and sales data into a clear picture of where revenue leaks occur.


### Problem Statement

Stores frequently face challenges like:  

- High stockouts leading to lost sales  
- Overstocked products increasing holding costs  
- Expired inventory creating unnecessary losses  
- Inefficient resource allocation due to lack of visibility  

These issues directly affect revenue, customer satisfaction, and operational efficiency. The goal was to **identify the top sources of profit loss and provide actionable insights**.

### Features

- **Stockout Analysis:** Identify products and stores most affected by stockouts.  
- **Overstock Risk:** Detect inventory items at risk of overstocking.  
- **Expired Inventory Tracking:** Highlight recurring expired products by store and product.  
- **Lost Revenue Estimation:** Quantify revenue losses due to stockouts and expiry.  
- **Interactive Dashboard:** Explore insights via filters, charts, and time-based analysis.  

### Methodology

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

### Screenshots / Demo

**Executive Summary**  
<img width="958" height="446" alt="inventory_executive_summary" src="https://github.com/user-attachments/assets/2247e6b3-88ac-4f2f-aa8e-9b7ed3ec2f6d" />

**Daily Stockout Trend**  

<img width="944" height="440" alt="stockout1" src="https://github.com/user-attachments/assets/43d343eb-2a41-499a-a970-a98c6887f8ae" />
<img width="941" height="434" alt="stockout2" src="https://github.com/user-attachments/assets/03089454-0ed1-4c47-a4a0-aa849d7126c7" />
<img width="956" height="425" alt="stockout3" src="https://github.com/user-attachments/assets/0172bd5c-3ea6-484f-b5dc-d484d1fa3285" />
<img width="956" height="453" alt="Screenshot 2026-01-26 013237" src="https://github.com/user-attachments/assets/96901a98-eaca-4ae0-9439-82a85aed26e8" />
 
*Shows stockouts across all stores — peak days highlighted.*

**Overstock Risk Analysis**  
<img width="959" height="445" alt="inventory_overstock_risk" src="https://github.com/user-attachments/assets/9797e939-f8c5-4e06-b61e-c764cd35c537" />

*Highlights products at risk of overstocking and potential holding cost impact.*

**Expired Inventory Dashboard**  
<img width="960" height="451" alt="inventory_expired_risk" src="https://github.com/user-attachments/assets/c4d3f1ad-f401-4efb-a7e5-33d5c91cd8fd" />
*Identifies recurring expired products by store and SKU.*

### Key Insights

- **Stockouts:** Lagos stores experienced stockouts 3× more than other regions, causing estimated ₦750,000 in lost revenue monthly.  
- **Overstock Risk:** Certain products were overstocked by 15% on average, inflating holding costs.  
- **Expired Products:** Recurring expired items accounted for ₦500,000 annual loss in multiple stores.  
- **Time & Day Patterns:** Stockouts peaked on Fridays; weekends had lower activity but some stores showed weekend spikes, indicating inconsistent demand forecasting.  


### Recommendations

- **Optimize Inventory Allocation:** Focus on high-risk stores to prevent stockouts — could save ~₦2M/month in lost revenue.  
- **Reduce Expired Products:** Implement proactive monitoring — recover ~5% of annual revenue.  
- **Resource & Staffing Planning:** Align staff and stock replenishment with peak demand periods to improve efficiency.  
- **Predictive Monitoring:** Extend the dashboard to include alerts for high-risk products or stores.

### Technologies / Tools

- **Python:** Pandas, NumPy for data analysis  
- **Streamlit:** Interactive dashboard  
- **Matplotlib & Plotly:** Visualizations
- 
### Installation & Setup

### Clone the repository
git clone https://github.com/456val/profit-leak-detection-supply-chain.git
cd profit-leak-detection-supply-chain

### Install dependencies
cd profit_leak_system
pip install -r requirements.txt

### Run the Streamlit app
streamlit run app.py

### Usage

This project identifies profit leaks in a supply chain by analyzing stockouts, overstock, and expired inventory.  

Once the Streamlit app is running, you can:  
- View dashboards of stockout rates, overstock risk, and lost revenue per store.  
- Identify products causing highest losses.  
- Explore visual insights to optimize inventory, reduce waste, and improve revenue.

### License
This project is open-source and licensed under the **MIT License**.  


