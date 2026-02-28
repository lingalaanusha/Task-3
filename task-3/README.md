# 📊 Sales Analytics & Deep Dive Analysis Project

## 🚀 Project Overview
This project consists of:

1️⃣ A Python-based Deep Dive Data Analysis  
2️⃣ A Power BI Interactive Dashboard  

The goal is to analyze customer behavior, sales performance, retention, and customer lifetime value (CLV).

---

# 🐍 Python Deep Dive Analysis

## 📌 Features Implemented
- Data Cleaning
- Correct Table Merge
- KPI Calculations
- Repeat Purchase Rate
- Cohort Retention Analysis
- Customer Lifetime Value (CLV)
- Heatmap Visualization

---

## 📈 KPIs Calculated
- Total Revenue
- Total Orders
- Total Customers
- Average Order Value (AOV)
- Repeat Purchase Rate
- Customer Lifetime Value (CLV)

---

## 📊 Cohort Analysis
- Monthly Cohorts Created
- Retention Matrix Generated
- Heatmap Visualization Saved
- Exported `cohort_retention.csv`

---

## 🛠 Python Libraries Used
- pandas
- numpy
- matplotlib
- seaborn

---

# 📊 Power BI Dashboard

## Dashboard Features
- KPI Cards (Revenue, Orders, Customers, AOV, Repeat Rate)
- Revenue Trend (Line Chart)
- Revenue by State (Bar Chart)
- Revenue by Segment (Pie Chart)
- Interactive Filtering

---

## 📁 Dataset Structure

### Customers Table
- id
- customer_name
- segment
- state
- city

### Orders Table
- id
- order_date
- ship_mode
- customer_id
- sales


---

# 📂 Project Structure

```

Sales-Analytics-Project/
│
├── data/
│   ├── customers.csv
│   ├── orders.csv
│
├── deep_dive_analysis.py
├── cohort_retention.csv
├── cohort_heatmap.png
├── Sales_Dashboard.pbix
│
├── README.md
└── requirements.txt

```

---

# ▶️ How to Run Python Analysis

1. Install dependencies:
```

pip install -r requirements.txt

```

2. Run:
```

deep_dive_analysis.py

```

Outputs:
- Cohort Retention CSV
- Heatmap Image
- KPI Summary in Console

---

# 💼 Business Use Case

This project helps businesses:
- Track sales performance
- Understand customer retention
- Measure repeat behavior
- Estimate customer lifetime value
- Identify high-performing segments

---

