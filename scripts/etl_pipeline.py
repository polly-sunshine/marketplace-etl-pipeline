import pandas as pd


# =========================================
# Load datasets
# =========================================

orders = pd.read_csv("data/olist_orders_dataset.csv")
order_items = pd.read_csv("data/olist_order_items_dataset.csv")


# =========================================
# Convert date columns
# =========================================

orders["order_purchase_timestamp"] = pd.to_datetime(
    orders["order_purchase_timestamp"]
)

orders["order_delivered_customer_date"] = pd.to_datetime(
    orders["order_delivered_customer_date"]
)


# =========================================
# Preview datasets
# =========================================

print("Orders dataset:")
print(orders.head())

print("\nOrder items dataset:")
print(order_items.head())


# =========================================
# Dataset information
# =========================================

print("\nOrders dataset info:")
print(orders.info())


# =========================================
# Missing values analysis
# =========================================

print("\nMissing values:")
print(orders.isnull().sum())


# =========================================
# Merge datasets
# =========================================

merged_data = orders.merge(
    order_items,
    on="order_id",
    how="inner"
)


# =========================================
# Create monthly revenue table
# =========================================

monthly_revenue = (
    merged_data
    .groupby(
        merged_data["order_purchase_timestamp"].dt.to_period("M")
    )["price"]
    .sum()
    .reset_index()
)

monthly_revenue.columns = [
    "month",
    "total_revenue"
]


# =========================================
# Export processed data
# =========================================

monthly_revenue.to_csv(
    "output/monthly_revenue.csv",
    index=False
)

print("\nMonthly revenue dataset created!")
print(monthly_revenue.head())

# =========================================
# Remove rows with missing delivery dates
# =========================================

clean_orders = orders.dropna(
    subset=["order_delivered_customer_date"]
)

print("\nClean orders dataset:")
print(clean_orders.head())

print("\nRemaining rows:")
print(len(clean_orders))

# =========================================
# Calculate delivery time
# =========================================

clean_orders["delivery_days"] = (
    clean_orders["order_delivered_customer_date"]
    - clean_orders["order_purchase_timestamp"]
).dt.days

print("\nDelivery days preview:")
print(
    clean_orders[
        ["order_id", "delivery_days"]
    ].head()
)

# =========================================
# Export cleaned dataset
# =========================================

clean_orders.to_csv(
    "output/clean_orders.csv",
    index=False
)

print("\nClean dataset exported!")