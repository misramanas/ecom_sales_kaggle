
"""
E-Commerce Sales Data - Exploratory Data Analysis (EDA)
Author: Manas Misra
Date: October 2024
Description: Comprehensive EDA on e-commerce sales dataset
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

# Set style for better visualizations
plt.style.use('seaborn-v0_8-darkgrid')
sns.set_palette("husl")

print("="*80)
print("E-COMMERCE SALES DATA - EXPLORATORY DATA ANALYSIS")
print("="*80)

# Load the dataset
df = pd.read_csv('ecommerce_sales_data.csv')

# Convert Order_Date to datetime
df['Order_Date'] = pd.to_datetime(df['Order_Date'])

print("\n1. DATASET OVERVIEW")
print("-"*80)
print(f"Dataset Shape: {df.shape}")
print(f"Total Records: {df.shape[0]:,}")
print(f"Total Features: {df.shape[1]}")
print(f"\nDate Range: {df['Order_Date'].min().strftime('%B %d, %Y')} to {df['Order_Date'].max().strftime('%B %d, %Y')}")
print(f"Total Days: {(df['Order_Date'].max() - df['Order_Date'].min()).days} days")

print("\n2. DATA TYPES AND MISSING VALUES")
print("-"*80)
print(df.info())
print(f"\nMissing Values:")
missing = df.isnull().sum()
if missing.sum() == 0:
    print("No missing values found in the dataset!")
else:
    print(missing[missing > 0])

print("\n3. STATISTICAL SUMMARY")
print("-"*80)
print(df.describe().round(2))

print("\n4. SALES ANALYSIS")
print("-"*80)
total_revenue = df['Final_Price'].sum()
total_orders = len(df)
avg_order_value = df['Final_Price'].mean()
total_items_sold = df['Quantity'].sum()

print(f"Total Revenue: ${total_revenue:,.2f}")
print(f"Total Orders: {total_orders:,}")
print(f"Average Order Value: ${avg_order_value:,.2f}")
print(f"Total Items Sold: {total_items_sold:,}")
print(f"Average Items per Order: {df['Quantity'].mean():.2f}")

print("\n5. CATEGORY ANALYSIS")
print("-"*80)
category_sales = df.groupby('Category').agg({
    'Final_Price': 'sum',
    'Order_ID': 'count',
    'Quantity': 'sum'
}).round(2)
category_sales.columns = ['Total_Revenue', 'Order_Count', 'Items_Sold']
category_sales = category_sales.sort_values('Total_Revenue', ascending=False)
print(category_sales)

print("\n6. TOP 10 PRODUCTS BY REVENUE")
print("-"*80)
product_sales = df.groupby('Product')['Final_Price'].sum().sort_values(ascending=False).head(10)
print(product_sales.round(2))

print("\n7. REGIONAL ANALYSIS")
print("-"*80)
region_sales = df.groupby('Region').agg({
    'Final_Price': ['sum', 'mean', 'count']
}).round(2)
region_sales.columns = ['Total_Revenue', 'Avg_Order_Value', 'Order_Count']
region_sales = region_sales.sort_values('Total_Revenue', ascending=False)
print(region_sales)

print("\n8. CUSTOMER SEGMENT ANALYSIS")
print("-"*80)
segment_sales = df.groupby('Customer_Segment').agg({
    'Final_Price': ['sum', 'mean', 'count']
}).round(2)
segment_sales.columns = ['Total_Revenue', 'Avg_Order_Value', 'Order_Count']
segment_sales = segment_sales.sort_values('Total_Revenue', ascending=False)
print(segment_sales)

print("\n9. PAYMENT METHOD DISTRIBUTION")
print("-"*80)
payment_dist = df['Payment_Method'].value_counts()
print(payment_dist)
print(f"\nMost Popular: {payment_dist.index[0]} ({payment_dist.values[0]} orders)")

print("\n10. DISCOUNT ANALYSIS")
print("-"*80)
orders_with_discount = df[df['Discount_Percent'] > 0]
print(f"Orders with Discount: {len(orders_with_discount):,} ({len(orders_with_discount)/len(df)*100:.1f}%)")
print(f"Total Discount Given: ${df['Discount_Amount'].sum():,.2f}")
print(f"Average Discount: ${df[df['Discount_Percent'] > 0]['Discount_Amount'].mean():,.2f}")
print(f"Average Discount Percentage: {df[df['Discount_Percent'] > 0]['Discount_Percent'].mean():.1f}%")

print("\n11. MONTHLY SALES TREND")
print("-"*80)
df['Month'] = df['Order_Date'].dt.month
df['Month_Name'] = df['Order_Date'].dt.strftime('%B')
monthly_sales = df.groupby(['Month', 'Month_Name'])['Final_Price'].sum().sort_index()
for (month, name), revenue in monthly_sales.items():
    print(f"{name:12s}: ${revenue:>12,.2f}")

print("\n12. SHIPPING METHOD PREFERENCES")
print("-"*80)
shipping_dist = df['Shipping_Method'].value_counts()
for method, count in shipping_dist.items():
    print(f"{method:15s}: {count:>5,} orders ({count/len(df)*100:>5.1f}%)")

print("\n13. KEY INSIGHTS & RECOMMENDATIONS")
print("-"*80)

# Find best performing category
best_category = category_sales.index[0]
best_category_revenue = category_sales.iloc[0]['Total_Revenue']

# Find best performing region
best_region = region_sales.index[0]
best_region_revenue = region_sales.iloc[0]['Total_Revenue']

# Find peak month
df_monthly = df.groupby('Month')['Final_Price'].sum()
peak_month_num = df_monthly.idxmax()
peak_month_name = df[df['Month'] == peak_month_num]['Month_Name'].iloc[0]
peak_month_revenue = df_monthly.max()

print(f"✓ Best Performing Category: {best_category} (${best_category_revenue:,.2f})")
print(f"✓ Best Performing Region: {best_region} (${best_region_revenue:,.2f})")
print(f"✓ Peak Sales Month: {peak_month_name} (${peak_month_revenue:,.2f})")
print(f"✓ Most Preferred Payment: {payment_dist.index[0]}")
print(f"✓ Discount Impact: {len(orders_with_discount)/len(df)*100:.1f}% of orders use discounts")

print("\n" + "="*80)
print("EDA COMPLETED SUCCESSFULLY!")
print("="*80)
