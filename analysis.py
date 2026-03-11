import pandas as pd
import matplotlib.pyplot as plt

# Load datasets
sales = pd.read_csv("sales.csv")
customers = pd.read_csv("customers.csv")

# Merge datasets
data = sales.merge(customers, on="customer_id", how="left")

# Create revenue column
data["total"] = data["price"] * data["quantity"]

# Sales per product
product_sales = data.groupby("product")["total"].sum()

# Sales per country
country_sales = data.groupby("country")["total"].sum()

# Monthly sales
data["date"] = pd.to_datetime(data["date"])
data["month"] = data["date"].dt.to_period("M")
monthly_sales = data.groupby("month")["total"].sum()

# 3 Charts
fig, axes = plt.subplots(1, 3, figsize=(15,5))

# Chart for product
product_sales.plot(kind="bar", ax=axes[0], title="Sales per Product")

# Chart for Country
country_sales.plot(kind="bar", ax=axes[1], title="Sales per Country")

# Chart for Montly Sales
monthly_sales.plot(kind="line", ax=axes[2], title="Monthly Sales Trend")

plt.tight_layout()
plt.show()