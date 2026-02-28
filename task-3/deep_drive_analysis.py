# import Libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# ============================================
# 1️⃣ LOAD DATA
# ============================================

customers = pd.read_csv("C:\\Users\\linga\\OneDrive\\Desktop\\task-3\\data\\customers.csv")
orders = pd.read_csv("C:\\Users\\linga\\OneDrive\\Desktop\\task-3\\data\\orders.csv")

# Clean column names
customers.columns = customers.columns.str.strip().str.lower()
orders.columns = orders.columns.str.strip().str.lower()

print("Customers Columns:", customers.columns)
print("Orders Columns:", orders.columns)

# ============================================
# 2️⃣ FIX DATA TYPES
# ============================================

customers['id'] = customers['id'].astype(str)
orders['customer_id'] = orders['customer_id'].astype(str)

orders['order_date'] = pd.to_datetime(orders['order_date'])

# ============================================
# 3️⃣ CORRECT MERGE
# ============================================

df = orders.merge(
    customers,
    left_on="customer_id",
    right_on="id",
    how="left"
)

print("\nData merged successfully ✅")

# ============================================
# 4️⃣ KPI CALCULATIONS
# ============================================

print("\n===== KPI SUMMARY =====")

total_revenue = df['sales'].sum()
total_orders = df['id_x'].nunique()   # order id
total_customers = df['customer_id'].nunique()
aov = total_revenue / total_orders

customer_orders = df.groupby('customer_id')['id_x'].nunique()
repeat_rate = (
    customer_orders[customer_orders > 1].count()
    / customer_orders.count()
) * 100

print(f"Total Revenue: {round(total_revenue,2)}")
print(f"Total Orders: {total_orders}")
print(f"Total Customers: {total_customers}")
print(f"Average Order Value (AOV): {round(aov,2)}")
print(f"Repeat Purchase Rate: {round(repeat_rate,2)}%")

# ============================================
# 5️⃣ COHORT ANALYSIS
# ============================================

print("\nPerforming Cohort Analysis...")

df['order_month'] = df['order_date'].dt.to_period('M')

df['cohort_month'] = (
    df.groupby('customer_id')['order_date']
      .transform('min')
      .dt.to_period('M')
)

df['cohort_index'] = (
    (df['order_month'].dt.year - df['cohort_month'].dt.year) * 12 +
    (df['order_month'].dt.month - df['cohort_month'].dt.month) + 1
)

cohort_data = (
    df.groupby(['cohort_month', 'cohort_index'])
      ['customer_id']
      .nunique()
      .reset_index()
)

cohort_counts = cohort_data.pivot(
    index='cohort_month',
    columns='cohort_index',
    values='customer_id'
)

retention = cohort_counts.divide(
    cohort_counts.iloc[:, 0],
    axis=0
)

print("\nCohort Retention Table:")
print(retention)

retention.to_csv("cohort_retention.csv")

# ============================================
# 6️⃣ HEATMAP
# ============================================

plt.figure(figsize=(12,6))
sns.heatmap(retention, annot=True, fmt=".0%", cmap="Blues")

plt.title("Customer Cohort Retention Analysis")
plt.ylabel("Cohort Month")
plt.xlabel("Cohort Index (Months)")
plt.tight_layout()

plt.savefig("cohort_heatmap.png")
plt.show()

# ============================================
# 7️⃣ CUSTOMER LIFETIME VALUE (CLV)
# ============================================

avg_order_value = df.groupby('customer_id')['sales'].mean()
purchase_frequency = df.groupby('customer_id')['id_x'].count()

clv = (avg_order_value * purchase_frequency).mean()

print(f"\nEstimated CLV: {round(clv,2)}")

print("\nAnalysis Completed Successfully 🚀")