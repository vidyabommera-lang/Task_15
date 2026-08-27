# Task 15 – Data Analysis Capstone Project
# Run: python Task15_Data_Analysis_Capstone.py
# The script downloads the public UCI Online Retail II dataset automatically.

import io
import urllib.request
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

URL = "https://archive.ics.uci.edu/ml/machine-learning-databases/00502/online_retail_II.xlsx"
sns.set_theme(style="whitegrid")

raw = urllib.request.urlopen(URL, timeout=60).read()
df = pd.read_excel(io.BytesIO(raw), sheet_name=0)

df = df.drop_duplicates().copy()
df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"], errors="coerce")
df["Quantity"] = pd.to_numeric(df["Quantity"], errors="coerce")
df["Price"] = pd.to_numeric(df["Price"], errors="coerce")
df = df.dropna(subset=["InvoiceDate", "Description", "Quantity", "Price"]).copy()
df["Revenue"] = df["Quantity"] * df["Price"]
df["Is_Return"] = df["Invoice"].astype(str).str.startswith("C") | (df["Quantity"] < 0)
sales = df[(df["Quantity"] > 0) & (df["Price"] > 0)].copy()

print("Rows after cleaning:", len(df))
print("Total revenue:", round(sales["Revenue"].sum(), 2))
print("Orders:", sales["Invoice"].nunique())
print("Customers:", sales["Customer ID"].nunique())
print("Units sold:", int(sales["Quantity"].sum()))

# Ten required visualizations
monthly = sales.set_index("InvoiceDate").resample("ME")["Revenue"].sum()
plt.figure(figsize=(10,5)); monthly.plot(); plt.title("1. Monthly Revenue"); plt.tight_layout(); plt.show()

country = sales.groupby("Country")["Revenue"].sum().sort_values(ascending=False).head(10)
plt.figure(figsize=(10,5)); country.sort_values().plot(kind="barh"); plt.title("2. Top 10 Countries by Revenue"); plt.tight_layout(); plt.show()

products = sales.groupby("Description")["Revenue"].sum().sort_values(ascending=False).head(10)
plt.figure(figsize=(10,6)); products.sort_values().plot(kind="barh"); plt.title("3. Top 10 Products by Revenue"); plt.tight_layout(); plt.show()

units_product = sales.groupby("Description")["Quantity"].sum().sort_values(ascending=False).head(10)
plt.figure(figsize=(10,6)); units_product.sort_values().plot(kind="barh"); plt.title("4. Top 10 Products by Units"); plt.tight_layout(); plt.show()

plt.figure(figsize=(9,5)); sns.histplot(sales["Revenue"].clip(upper=sales["Revenue"].quantile(.99)), bins=50, kde=True); plt.title("5. Revenue Distribution"); plt.tight_layout(); plt.show()

sample = sales.sample(min(5000, len(sales)), random_state=42)
plt.figure(figsize=(9,5)); sns.scatterplot(data=sample, x="Price", y="Quantity", alpha=.35); plt.title("6. Quantity vs Price"); plt.tight_layout(); plt.show()

weekday = sales.assign(Weekday=sales["InvoiceDate"].dt.day_name()).groupby("Weekday")["Revenue"].sum()
plt.figure(figsize=(9,5)); weekday.plot(kind="bar"); plt.title("7. Revenue by Weekday"); plt.tight_layout(); plt.show()

hourly = sales.groupby(sales["InvoiceDate"].dt.hour)["Revenue"].sum()
plt.figure(figsize=(9,5)); hourly.plot(kind="bar"); plt.title("8. Revenue by Hour"); plt.tight_layout(); plt.show()

cust_rev = sales.groupby("Customer ID")["Revenue"].sum()
plt.figure(figsize=(9,5)); sns.histplot(cust_rev.clip(upper=cust_rev.quantile(.99)), bins=40); plt.title("9. Customer Revenue Distribution"); plt.tight_layout(); plt.show()

plt.figure(figsize=(6,4)); sns.heatmap(sales[["Quantity","Price","Revenue"]].corr(), annot=True, fmt=".2f", cmap="Blues"); plt.title("10. Correlation Matrix"); plt.tight_layout(); plt.show()

customer_summary = sales.groupby("Customer ID").agg(
    Revenue=("Revenue","sum"), Orders=("Invoice","nunique"),
    Units=("Quantity","sum"), Last_Purchase=("InvoiceDate","max")
).sort_values("Revenue", ascending=False)

print("\nTop 10 customers:")
print(customer_summary.head(10))

print("\nBusiness recommendations:")
print("1. Prioritize high-revenue products for inventory.")
print("2. Retain high-value customers with loyalty campaigns.")
print("3. Use time trends for marketing and staffing.")
print("4. Investigate high-return products.")
print("5. Review extreme price/quantity observations for anomalies.")
