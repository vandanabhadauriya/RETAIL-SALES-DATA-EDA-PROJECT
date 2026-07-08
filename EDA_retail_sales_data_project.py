"""
============================================================
Project Name : Retail Sales Exploratory Data Analysis (EDA)

Tools Used:
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn

Objective:
To analyze retail sales data, identify sales trends,
customer behavior, and generate business insights
using Exploratory Data Analysis (EDA).

Dataset:
retail_sales_dataset_1000_rows_updated.csv

Author : Kumkum
============================================================
"""

print("=" * 70)
print("        RETAIL SALES EXPLORATORY DATA ANALYSIS (EDA)")
print("=" * 70)

# ==========================================================
# Import Libraries
# ==========================================================

import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

plt.style.use("ggplot")
os.makedirs("Images", exist_ok=True)

# Load Dataset
data = pd.read_csv("retail_sales_dataset EDA project.csv")

# Dataset Preview
print("\nFirst 5 Rows")
print("-" * 60)
print(data.head())

# Dataset Shape
print("\nDataset Shape")
print("-" * 60)
print(f"Rows    : {data.shape[0]}")
print(f"Columns : {data.shape[1]}")

# Dataset Information
print("\nDataset Information")
print("-" * 60)
print(data.info())

# Column Names
print("\nColumns")
print("-" * 60)

for column in data.columns:
    print(column)

# ==========================================================
# Missing Values
# ==========================================================

print("\nMissing Values")
print("-" * 60)

missing = data.isnull().sum()

print(missing)

# ==========================================================
# Duplicate Values
# ==========================================================

print("\nDuplicate Records")
print("-" * 60)

duplicates = data.duplicated().sum()

print("Total Duplicate Rows :", duplicates)

# ==========================================================
# Data Types
# ==========================================================

print("\nData Types")
print("-" * 60)

print(data.dtypes)

# ==========================================================
# Summary Statistics
# ==========================================================

print("\nSummary Statistics")
print("-" * 60)

print(data.describe())

# ==========================================================
# Convert Date
# ==========================================================

data["Date"] = pd.to_datetime(data["Date"])

data["Month"] = data["Date"].dt.month_name()

# ==========================================================
# KPI Analysis
# ==========================================================

print("\n")
print("=" * 60)
print("KPI ANALYSIS")
print("=" * 60)

total_transactions = data["Transaction_ID"].nunique()

total_customers = data["Customer_ID"].nunique()

total_revenue = data["Total_Amount"].sum()

average_order = data["Total_Amount"].mean()

average_rating = data["Rating"].mean()

average_discount = data["Discount"].mean()

print(f"Total Transactions : {total_transactions}")
print(f"Total Customers    : {total_customers}")
print(f"Total Revenue      : ₹{total_revenue:,.2f}")
print(f"Average Order      : ₹{average_order:,.2f}")
print(f"Average Rating     : {average_rating:.2f}")
print(f"Average Discount   : {average_discount:.2f}%")


print("\n📊 Analysis:")
print("Key performance indicators were calculated to understand")
print("overall business performance.")

print("\n👀 Observation:")
print(f"The dataset contains {total_transactions} transactions")
print(f"from {total_customers} unique customers.")

print("\n💡 Business Insight:")
print("KPIs provide an overall understanding of revenue,")
print("customer base, and purchasing behavior.")

# ==========================================================
# Category Wise Sales Analysis
# ==========================================================

print("\n" + "=" * 60)
print("CATEGORY WISE SALES ANALYSIS")
print("=" * 60)

category_sales = (
    data.groupby("Product_Category")["Total_Amount"]
    .sum()
    .sort_values(ascending=False)
)

print(category_sales)

# ---------------- Bar Chart ----------------

plt.figure(figsize=(10,6))

plt.bar(
    category_sales.index,
    category_sales.values
)

plt.title(
    "Category Wise Sales",
    fontsize=15,
    fontweight="bold"
)

plt.xlabel("Product Category", fontsize=12)
plt.ylabel("Total Sales (₹)", fontsize=12)

plt.xticks(rotation=30)

plt.tight_layout()

plt.savefig("Images/category_sales.png", dpi=300)

plt.show()

# ---------------- Dynamic Observation ----------------

top_category = category_sales.idxmax()
top_sales = category_sales.max()

low_category = category_sales.idxmin()
low_sales = category_sales.min()

print("\n📊 Analysis:")
print("Category-wise sales were analyzed to identify the")
print("highest and lowest revenue-generating product categories.")

print("\n👀 Observation:")
print(f"{top_category} generated the highest sales (₹{top_sales:,.2f}).")
print(f"{low_category} generated the lowest sales (₹{low_sales:,.2f}).")

print("\n💡 Business Insight:")
print(f"Maintain sufficient inventory for {top_category}.")
print(f"Increase marketing efforts for {low_category}.")
print("Use category performance for inventory planning.")

# ==========================================================
# City Wise Sales Analysis
# ==========================================================

print("\n" + "=" * 60)
print("CITY WISE SALES ANALYSIS")
print("=" * 60)

city_sales = (
    data.groupby("City")["Total_Amount"]
    .sum()
    .sort_values(ascending=False)
)

print(city_sales)

# ---------------- Bar Chart ----------------

plt.figure(figsize=(10,6))

plt.bar(
    city_sales.index,
    city_sales.values
)

plt.title(
    "City Wise Sales",
    fontsize=15,
    fontweight="bold"
)

plt.xlabel("City", fontsize=12)
plt.ylabel("Total Sales (₹)", fontsize=12)

plt.xticks(rotation=30)

plt.tight_layout()

plt.savefig("Images/city_sales.png", dpi=300)

plt.show()

# ---------------- Dynamic Observation ----------------

top_city = city_sales.idxmax()
top_city_sales = city_sales.max()

low_city = city_sales.idxmin()
low_city_sales = city_sales.min()

print("\n📊 Analysis:")
print("City-wise sales were analyzed to compare revenue")
print("generated across different cities.")

print("\n👀 Observation:")
print(f"{top_city} generated the highest sales (₹{top_city_sales:,.2f}).")
print(f"{low_city} generated the lowest sales (₹{low_city_sales:,.2f}).")

print("\n💡 Business Insight:")
print(f"Increase inventory availability in {top_city}.")
print(f"Investigate the reasons behind lower sales in {low_city}.")
print("Run location-specific promotional campaigns to improve performance.")

# ==========================================================
# Gender Wise Sales Analysis
# ==========================================================

print("\n" + "="*60)
print("GENDER WISE SALES ANALYSIS")
print("="*60)

gender_sales = (
    data.groupby("Gender")["Total_Amount"]
    .sum()
    .sort_values(ascending=False)
)

print(gender_sales)

# ---------------- Bar Chart ----------------

plt.figure(figsize=(8,5))

gender_sales.plot(
    kind="bar"
)

plt.title("Gender Wise Sales", fontsize=15, fontweight="bold")
plt.xlabel("Gender")
plt.ylabel("Total Sales (₹)")

plt.xticks(rotation=0)

plt.tight_layout()
plt.savefig("Images/gender_sales.png", dpi=300)
plt.show()

top_gender = gender_sales.idxmax()
top_gender_sales = gender_sales.max()

print("\n📊 Analysis:")
print("Gender-wise sales were analyzed to compare purchasing contribution.")

print("\n👀 Observation:")
print(f"{top_gender} customers generated the highest sales (₹{top_gender_sales:,.2f}).")

print("\n💡 Business Insight:")
print("Create personalized marketing campaigns for different customer groups.")
print("Understand purchasing behavior to increase overall sales.")

# ==========================================================
# Age Distribution Analysis
# ==========================================================

print("\n" + "="*60)
print("AGE DISTRIBUTION")
print("="*60)

print(data["Age"].describe())

plt.figure(figsize=(10,5))

plt.hist(
    data["Age"],
    bins=15,
    edgecolor="black"
)

plt.title("Age Distribution", fontsize=15, fontweight="bold")
plt.xlabel("Age")
plt.ylabel("Number of Customers")

plt.tight_layout()
plt.savefig("Images/age_distribution.png", dpi=300)
plt.show()

average_age = data["Age"].mean()

print("\n📊 Analysis:")
print("Customer age distribution helps identify the dominant age group.")

print("\n👀 Observation:")
print(f"Average customer age is {average_age:.1f} years.")

print("\n💡 Business Insight:")
print("Target promotions based on the most active customer age groups.")

# ==========================================================
# Quantity Analysis
# ==========================================================

print("\n" + "="*60)
print("QUANTITY ANALYSIS")
print("="*60)

quantity = data["Quantity"].value_counts().sort_index()

print(quantity)

plt.figure(figsize=(8,5))

quantity.plot(
    kind="bar"
)

plt.title("Quantity Distribution", fontsize=15, fontweight="bold")
plt.xlabel("Quantity")
plt.ylabel("Number of Orders")

plt.xticks(rotation=0)

plt.tight_layout()
plt.savefig("Images/quantity_distribution.png", dpi=300)
plt.show()

top_quantity = quantity.idxmax()

print("\n📊 Analysis:")
print("Quantity analysis identifies the most common purchase quantity.")

print("\n👀 Observation:")
print(f"Most customers purchased {top_quantity} item(s) per transaction.")

print("\n💡 Business Insight:")
print("Bundle offers can encourage customers to purchase more items.")

# ==========================================================
# Price Distribution Analysis
# ==========================================================

print("\n" + "="*60)
print("PRICE DISTRIBUTION")
print("="*60)

print(data["Price_per_Unit"].describe())

plt.figure(figsize=(10,5))

plt.hist(
    data["Price_per_Unit"],
    bins=15,
    edgecolor="black"
)

plt.title("Price Distribution", fontsize=15, fontweight="bold")
plt.xlabel("Price Per Unit (₹)")
plt.ylabel("Frequency")

plt.tight_layout()
plt.savefig("Images/price_distribution.png", dpi=300)
plt.show()

average_price = data["Price_per_Unit"].mean()

print("\n📊 Analysis:")
print("Price distribution helps understand product pricing patterns.")

print("\n👀 Observation:")
print(f"Average product price is ₹{average_price:,.2f}.")

print("\n💡 Business Insight:")
print("Maintain a balanced product mix across different price ranges.")
print("Review pricing strategy for premium and budget products.")

# ==========================================================
# Monthly Sales Trend
# ==========================================================

print("\n" + "=" * 60)
print("MONTHLY SALES TREND")
print("=" * 60)

month_order = [
    "January", "February", "March", "April", "May", "June",
    "July", "August", "September", "October", "November", "December"
]

monthly_sales = (
    data.groupby("Month")["Total_Amount"]
    .sum()
    .reindex(month_order)
)

print(monthly_sales)

plt.figure(figsize=(12,6))

plt.plot(
    monthly_sales.index,
    monthly_sales.values,
    marker="o",
    linewidth=2.5
)

plt.title("Monthly Sales Trend", fontsize=16, fontweight="bold")
plt.xlabel("Month")
plt.ylabel("Total Sales (₹)")
plt.xticks(rotation=45)

plt.grid(True, linestyle="--", alpha=0.5)

plt.tight_layout()
plt.savefig("Images/monthly_sales.png", dpi=300)
plt.show()

top_month = monthly_sales.idxmax()
low_month = monthly_sales.idxmin()

print("\n📊 Analysis:")
print("Monthly sales trend was analyzed to identify seasonal patterns.")

print("\n👀 Observation:")
print(f"Highest sales were recorded in {top_month}.")
print(f"Lowest sales were recorded in {low_month}.")

print("\n💡 Business Insight:")
print("Increase inventory before high-sales months.")
print("Run promotional campaigns during low-sales months.")

# ==========================================================
# Rating Analysis
# ==========================================================

print("\n" + "=" * 60)
print("RATING ANALYSIS")
print("=" * 60)

rating_count = data["Rating"].value_counts().sort_index()

print(rating_count)

plt.figure(figsize=(8,5))

rating_count.plot(kind="bar")

plt.title("Customer Rating Distribution", fontsize=16, fontweight="bold")
plt.xlabel("Rating")
plt.ylabel("Number of Customers")

plt.xticks(rotation=0)

plt.tight_layout()
plt.savefig("Images/rating_analysis.png", dpi=300)
plt.show()

most_rating = rating_count.idxmax()

print("\n📊 Analysis:")
print("Customer ratings were analyzed to measure satisfaction.")

print("\n👀 Observation:")
print(f"Rating {most_rating} was given most frequently.")

print("\n💡 Business Insight:")
print("Analyze customer feedback to improve overall satisfaction.")
print("Encourage more positive reviews through better service.")

# ==========================================================
# Discount Analysis
# ==========================================================

print("\n" + "=" * 60)
print("DISCOUNT ANALYSIS")
print("=" * 60)

discount_sales = (
    data.groupby("Discount")["Total_Amount"]
    .sum()
)

print(discount_sales)

plt.figure(figsize=(8,5))

discount_sales.plot(kind="bar")

plt.title("Discount vs Total Sales", fontsize=16, fontweight="bold")
plt.xlabel("Discount (%)")
plt.ylabel("Total Sales (₹)")

plt.xticks(rotation=0)

plt.tight_layout()
plt.savefig("Images/discount_analysis.png", dpi=300)
plt.show()

best_discount = discount_sales.idxmax()

print("\n📊 Analysis:")
print("Sales were compared across different discount levels.")

print("\n👀 Observation:")
print(f"{best_discount}% discount generated the highest revenue.")

print("\n💡 Business Insight:")
print("Evaluate which discount levels maximize revenue instead of only increasing sales volume.")

# ==========================================================
# Top 10 Customers
# ==========================================================

print("\n" + "=" * 60)
print("TOP 10 CUSTOMERS")
print("=" * 60)

top_customers = (
    data.groupby("Customer_ID")["Total_Amount"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print(top_customers)

plt.figure(figsize=(12,5))

top_customers.plot(kind="bar")

plt.title("Top 10 Customers by Revenue", fontsize=16, fontweight="bold")
plt.xlabel("Customer ID")
plt.ylabel("Total Sales (₹)")

plt.xticks(rotation=45)

plt.tight_layout()
plt.savefig("Images/top_customers.png", dpi=300)
plt.show()

print("\n📊 Analysis:")
print("Top customers were identified based on total purchase value.")

print("\n👀 Observation:")
print("A small group of customers contributed significantly to total revenue.")

print("\n💡 Business Insight:")
print("Offer loyalty rewards and exclusive offers to high-value customers.")

# ==========================================================
# Revenue Distribution
# ==========================================================

print("\n" + "=" * 60)
print("REVENUE DISTRIBUTION")
print("=" * 60)

plt.figure(figsize=(10,5))

plt.hist(
    data["Total_Amount"],
    bins=15,
    edgecolor="black"
)

plt.title("Revenue Distribution", fontsize=16, fontweight="bold")
plt.xlabel("Total Amount (₹)")
plt.ylabel("Frequency")

plt.tight_layout()
plt.savefig("Images/revenue_distribution.png", dpi=300)
plt.show()

print("\n📊 Analysis:")
print("Revenue distribution was analyzed to understand transaction values.")

print("\n👀 Observation:")
print("The dataset contains a mix of low, medium, and high-value transactions.")

print("\n💡 Business Insight:")
print("Use transaction value segmentation for targeted marketing and pricing strategies.")

# ==========================================================
# Correlation Heatmap
# ==========================================================

print("\n" + "="*60)
print("CORRELATION HEATMAP")
print("="*60)

numeric_data = data[[
    "Age",
    "Quantity",
    "Price_per_Unit",
    "Discount",
    "Rating",
    "Total_Amount"
]]

correlation = numeric_data.corr()

print(correlation)

plt.figure(figsize=(10,6))

sns.heatmap(
    correlation,
    annot=True,
    cmap="Blues",
    linewidths=0.5,
    fmt=".2f"
)

plt.title(
    "Correlation Heatmap",
    fontsize=15,
    fontweight="bold"
)

plt.tight_layout()

plt.savefig("Images/correlation_heatmap.png", dpi=300)

plt.show()

print("\n📊 Analysis:")
print("The correlation heatmap measures the relationship between numerical variables.")

print("\n👀 Observation:")
print("Strong positive values indicate variables that increase together,")
print("while negative values indicate an inverse relationship.")

print("\n💡 Business Insight:")
print("Highly correlated variables can improve sales forecasting and business planning.")
print("Weak correlations suggest additional factors influence customer behavior.")

# ==========================================================
# Outlier Detection
# ==========================================================

print("\n" + "="*60)
print("OUTLIER DETECTION")
print("="*60)

plt.figure(figsize=(12,6))

sns.boxplot(
    x=data["Total_Amount"]
)

plt.title(
    "Outlier Detection - Total Amount",
    fontsize=15,
    fontweight="bold"
)

plt.tight_layout()

plt.savefig("Images/outlier_detection.png", dpi=300)

plt.show()

Q1 = data["Total_Amount"].quantile(0.25)
Q3 = data["Total_Amount"].quantile(0.75)

IQR = Q3 - Q1

lower = Q1 - 1.5 * IQR
upper = Q3 + 1.5 * IQR

outliers = data[
    (data["Total_Amount"] < lower) |
    (data["Total_Amount"] > upper)
]

print("Total Outliers :", len(outliers))

print("\n📊 Analysis:")
print("Outlier detection identifies unusually high or low transaction values.")

print("\n👀 Observation:")
print(f"Total outlier transactions found: {len(outliers)}")

print("\n💡 Business Insight:")
print("Review unusually large transactions for business opportunities or data quality issues.")

# ==========================================================
# Pair Plot
# ==========================================================

print("\n" + "="*60)
print("PAIR PLOT")
print("="*60)

sns.pairplot(
    data[[
        "Age",
        "Quantity",
        "Price_per_Unit",
        "Discount",
        "Rating",
        "Total_Amount"
    ]]
)

plt.savefig("Images/pairplot.png", dpi=300)

plt.show()

print("\n📊 Analysis:")
print("Pair Plot visualizes relationships between all numerical variables.")

print("\n👀 Observation:")
print("It helps identify trends, clusters, and possible correlations.")

print("\n💡 Business Insight:")
print("Use these relationships for customer segmentation and predictive modeling.")

# ==========================================================
# Final Business Insights
# ==========================================================

print("\n" + "="*60)
print("FINAL BUSINESS INSIGHTS")
print("="*60)

print("\n📌 1. Product Category")
print("- Focus inventory on top-performing product categories.")
print("- Improve promotions for low-performing categories.")

print("\n📌 2. City Performance")
print("- Increase stock in high-performing cities.")
print("- Launch targeted campaigns in low-performing cities.")

print("\n📌 3. Customer Demographics")
print("- Analyze customer behavior by gender and age.")
print("- Personalize marketing campaigns.")

print("\n📌 4. Seasonal Trends")
print("- Prepare inventory before peak months.")
print("- Boost marketing during low-sales periods.")

print("\n📌 5. Pricing & Discounts")
print("- Optimize discount strategy based on revenue performance.")
print("- Avoid unnecessary discounts that reduce profitability.")

print("\n📌 6. Customer Satisfaction")
print("- Improve service quality to increase ratings.")
print("- Monitor customer feedback regularly.")

print("\n📌 7. High-Value Customers")
print("- Reward loyal customers.")
print("- Build customer retention programs.")

print("\n📌 8. Data Analytics")
print("- Use correlation analysis to support forecasting.")
print("- Continue monitoring KPIs for better decision-making.")

# ==========================================================
# Overall Conclusion
# ==========================================================

print("\n" + "="*60)
print("OVERALL CONCLUSION")
print("="*60)

print("""
This Exploratory Data Analysis (EDA) project examined retail sales
performance using Python, Pandas, Matplotlib, and Seaborn.

The analysis identified:
✔ Customer purchasing behavior
✔ Product category performance
✔ City-wise revenue
✔ Monthly sales trends
✔ Discount impact
✔ Customer ratings
✔ Revenue distribution
✔ Top customers
✔ Correlation between variables
✔ Outliers

These insights can help improve inventory planning,
marketing strategy, customer engagement,
and data-driven business decisions.
""")

print("="*60)
print("Retail Sales EDA Project Completed Successfully")
print("="*60)