
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Create Output folder if it does not exist
os.makedirs("Output", exist_ok=True)

# Load the dataset
df = pd.read_csv(
    "Dataset/Sample - Superstore.csv",
    encoding="latin1"
)

# Display first five rows
print("FIRST FIVE ROWS:")
print(df.head())

# Display dataset shape
print("\nDATASET SHAPE:")
print(df.shape)

# Display column names
print("\nCOLUMN NAMES:")
print(df.columns.tolist())

# Display dataset information
print("\nDATASET INFORMATION:")
df.info()

# Check missing values
print("\nMISSING VALUES:")
print(df.isnull().sum())

# Check duplicate records
print("\nDUPLICATE RECORDS:")
print(df.duplicated().sum())


# ==========================================
# DATA CLEANING AND PREPROCESSING
# ==========================================

print("\n========== DATA CLEANING ==========")

# Check and remove duplicate records
print("Duplicates before cleaning:", df.duplicated().sum())

df = df.drop_duplicates()

# Convert date columns into datetime format
df["Order Date"] = pd.to_datetime(
    df["Order Date"],
    errors="coerce"
)

df["Ship Date"] = pd.to_datetime(
    df["Ship Date"],
    errors="coerce"
)

# Remove rows with missing important values
df = df.dropna(
    subset=[
        "Order ID",
        "Order Date",
        "Product Name",
        "Sales",
        "Quantity"
    ]
)

# Remove invalid sales and quantity values
df = df[
    (df["Sales"] >= 0) &
    (df["Quantity"] > 0)
]

# Create additional date columns
df["Year"] = df["Order Date"].dt.year
df["Month"] = df["Order Date"].dt.month
df["Month_Name"] = df["Order Date"].dt.month_name()

# Display cleaned dataset information
print("\nCLEANED DATASET SHAPE:")
print(df.shape)

print("\nMISSING VALUES AFTER CLEANING:")
print(df.isnull().sum())

# Save cleaned dataset
df.to_csv(
    "Output/cleaned_superstore_data.csv",
    index=False
)

print("\nCleaned dataset saved successfully!")


# ==========================================
# BUSINESS KPI ANALYSIS
# ==========================================

print("\n========== BUSINESS KPI ANALYSIS ==========")

# Calculate total sales
total_sales = df["Sales"].sum()

# Calculate total profit
total_profit = df["Profit"].sum()

# Calculate total orders
total_orders = df["Order ID"].nunique()

# Calculate total quantity sold
total_quantity = df["Quantity"].sum()

# Calculate average order value
average_order_value = total_sales / total_orders

# Calculate average discount
average_discount = df["Discount"].mean() * 100

# Display KPI results
print("Total Sales: $", round(total_sales, 2))
print("Total Profit: $", round(total_profit, 2))
print("Total Orders:", total_orders)
print("Total Quantity Sold:", total_quantity)
print("Average Order Value: $", round(average_order_value, 2))
print("Average Discount:", round(average_discount, 2), "%")

# Save KPI results
kpi_data = {
    "Metric": [
        "Total Sales",
        "Total Profit",
        "Total Orders",
        "Total Quantity Sold",
        "Average Order Value",
        "Average Discount"
    ],
    "Value": [
        total_sales,
        total_profit,
        total_orders,
        total_quantity,
        average_order_value,
        average_discount
    ]
}

kpi_df = pd.DataFrame(kpi_data)

kpi_df.to_csv(
    "Output/business_kpis.csv",
    index=False
)

print("\nBusiness KPI report saved successfully!")


# ==========================================
# MONTHLY SALES TREND ANALYSIS
# ==========================================

print("\n========== MONTHLY SALES ANALYSIS ==========")

# Group sales by month
monthly_sales = df.groupby(
    df["Order Date"].dt.to_period("M")
)["Sales"].sum()

# Display monthly sales
print("\nMONTHLY SALES:")
print(monthly_sales)

# Save monthly sales data
monthly_sales.to_csv(
    "Output/monthly_sales.csv"
)

# Create monthly sales chart
plt.figure(figsize=(12, 6))

monthly_sales.index = monthly_sales.index.astype(str)

plt.plot(
    monthly_sales.index,
    monthly_sales.values,
    marker="o",
    linewidth=2
)

plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Total Sales ($)")
plt.xticks(rotation=90)
plt.grid(True)

plt.tight_layout()

plt.savefig("Output/monthly_sales.png")

plt.show()

print("\nMonthly sales analysis completed!")


# ==========================================
# CATEGORY-WISE SALES ANALYSIS
# ==========================================

print("\n========== CATEGORY SALES ANALYSIS ==========")

# Calculate sales for each category
category_sales = df.groupby(
    "Category"
)["Sales"].sum().sort_values(ascending=False)

# Display category sales
print("\nCATEGORY-WISE SALES:")
print(category_sales)

# Save category sales data
category_sales.to_csv(
    "Output/category_sales.csv"
)

# Create category sales chart
plt.figure(figsize=(9, 6))

sns.barplot(
    x=category_sales.index,
    y=category_sales.values
)

plt.title("Category-Wise Sales Performance")
plt.xlabel("Product Category")
plt.ylabel("Total Sales ($)")

plt.tight_layout()

plt.savefig("Output/category_sales.png")

plt.show()

print("\nCategory sales analysis completed!")


# ==========================================
# TOP 10 BEST-SELLING PRODUCTS
# ==========================================

print("\n========== TOP 10 PRODUCTS ANALYSIS ==========")

# Calculate total sales for each product
top_products = df.groupby(
    "Product Name"
)["Sales"].sum().sort_values(ascending=False).head(10)

# Display top 10 products
print("\nTOP 10 PRODUCTS BY SALES:")
print(top_products)

# Save top 10 products data
top_products.to_csv(
    "Output/top_10_products.csv"
)

# Create horizontal bar chart
plt.figure(figsize=(12, 7))

sns.barplot(
    x=top_products.values,
    y=top_products.index
)

plt.title("Top 10 Best-Selling Products")
plt.xlabel("Total Sales ($)")
plt.ylabel("Product Name")

plt.tight_layout()

plt.savefig("Output/top_products.png")

plt.show()

print("\nTop 10 products analysis completed!")


# ==========================================
# REGIONAL SALES ANALYSIS
# ==========================================

print("\n========== REGIONAL SALES ANALYSIS ==========")

# Calculate sales by region
region_sales = df.groupby(
    "Region"
)["Sales"].sum().sort_values(ascending=False)

# Display regional sales
print("\nREGIONAL SALES:")
print(region_sales)

# Save regional sales data
region_sales.to_csv(
    "Output/regional_sales.csv"
)

# Create regional sales chart
plt.figure(figsize=(9, 6))

sns.barplot(
    x=region_sales.index,
    y=region_sales.values
)

plt.title("Regional Sales Performance")
plt.xlabel("Region")
plt.ylabel("Total Sales ($)")

plt.tight_layout()

plt.savefig("Output/regional_sales.png")

plt.show()

print("\nRegional sales analysis completed!")
print("\n========== CATEGORY PROFIT ANALYSIS ==========")

category_profit = df.groupby("Category")["Profit"].sum()
category_profit = category_profit.sort_values(ascending=False)

print("\nCATEGORY-WISE PROFIT:")
print(category_profit)

category_profit.to_csv("Output/category_profit.csv")

plt.figure(figsize=(9, 6))
sns.barplot(x=category_profit.index, y=category_profit.values)

plt.title("Category-Wise Profit Analysis")
plt.xlabel("Category")
plt.ylabel("Total Profit ($)")

plt.tight_layout()
plt.savefig("Output/category_profit.png")
plt.show()

print("\nCategory profit analysis completed!")
print("\n========== CUSTOMER SEGMENT ANALYSIS ==========")

segment_sales = df.groupby("Segment")["Sales"].sum()
segment_sales = segment_sales.sort_values(ascending=False)

print("\nCUSTOMER SEGMENT SALES:")
print(segment_sales)

segment_sales.to_csv("Output/segment_sales.csv")

plt.figure(figsize=(8, 8))
plt.pie(
    segment_sales.values,
    labels=segment_sales.index,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Sales Distribution by Customer Segment")
plt.tight_layout()
plt.savefig("Output/customer_segment.png")
plt.show()

print("\nCustomer segment analysis completed!")

print("\n========== SHIPPING ANALYSIS ==========")

df["Shipping_Days"] = (
    df["Ship Date"] - df["Order Date"]
).dt.days

shipping_analysis = (
    df.groupby("Ship Mode")["Shipping_Days"]
    .mean()
    .sort_values()
)

print("\nAVERAGE SHIPPING DAYS:")
print(shipping_analysis)

shipping_analysis.to_csv("Output/shipping_analysis.csv")

plt.figure(figsize=(9, 6))
sns.barplot(
    x=shipping_analysis.index,
    y=shipping_analysis.values
)

plt.title("Average Shipping Time by Shipping Mode")
plt.xlabel("Shipping Mode")
plt.ylabel("Average Shipping Days")

plt.tight_layout()
plt.savefig("Output/shipping_analysis.png")
plt.show()

print("\nShipping analysis completed!")
print("\n========== EXPORTING RESULTS ==========")

category_sales.to_csv("Output/category_sales.csv")
region_sales.to_csv("Output/regional_sales.csv")
top_products.to_csv("Output/top_10_products.csv")
category_profit.to_csv("Output/category_profit.csv")
segment_sales.to_csv("Output/segment_sales.csv")
monthly_sales.to_csv("Output/monthly_sales.csv")
shipping_analysis.to_csv("Output/shipping_analysis.csv")

print("\nAll analysis results exported successfully!")