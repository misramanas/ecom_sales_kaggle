
"""
E-Commerce Sales Data - Data Visualizations
Author: Manas Misra
Date: October 2024
Description: Creating visualizations for EDA insights
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import warnings
warnings.filterwarnings('ignore')

# Set style
plt.style.use('seaborn-v0_8-whitegrid')
sns.set_palette("Set2")

# Load data
df = pd.read_csv('ecommerce_sales_data.csv')
df['Order_Date'] = pd.to_datetime(df['Order_Date'])
df['Month'] = df['Order_Date'].dt.month
df['Month_Name'] = df['Order_Date'].dt.strftime('%B')

# Create figure with subplots
fig = plt.figure(figsize=(20, 12))

# 1. Sales by Category
ax1 = plt.subplot(2, 3, 1)
category_sales = df.groupby('Category')['Final_Price'].sum().sort_values(ascending=False)
category_sales.plot(kind='bar', color='steelblue', ax=ax1)
ax1.set_title('Total Revenue by Category', fontsize=14, fontweight='bold')
ax1.set_xlabel('Category', fontsize=11)
ax1.set_ylabel('Revenue ($)', fontsize=11)
ax1.tick_params(axis='x', rotation=45)
for i, v in enumerate(category_sales.values):
    ax1.text(i, v + 5000, f'${v:,.0f}', ha='center', fontsize=9)

# 2. Monthly Sales Trend
ax2 = plt.subplot(2, 3, 2)
monthly_sales = df.groupby('Month')['Final_Price'].sum()
ax2.plot(monthly_sales.index, monthly_sales.values, marker='o', linewidth=2, markersize=8, color='green')
ax2.fill_between(monthly_sales.index, monthly_sales.values, alpha=0.3, color='green')
ax2.set_title('Monthly Sales Trend', fontsize=14, fontweight='bold')
ax2.set_xlabel('Month', fontsize=11)
ax2.set_ylabel('Revenue ($)', fontsize=11)
ax2.grid(True, alpha=0.3)

# 3. Regional Distribution
ax3 = plt.subplot(2, 3, 3)
region_sales = df.groupby('Region')['Final_Price'].sum()
colors = ['#ff9999', '#66b3ff', '#99ff99', '#ffcc99']
wedges, texts, autotexts = ax3.pie(region_sales.values, labels=region_sales.index, autopct='%1.1f%%',
                                     startangle=90, colors=colors)
ax3.set_title('Sales Distribution by Region', fontsize=14, fontweight='bold')
for autotext in autotexts:
    autotext.set_color('white')
    autotext.set_fontweight('bold')

# 4. Top 10 Products
ax4 = plt.subplot(2, 3, 4)
top_products = df.groupby('Product')['Final_Price'].sum().sort_values(ascending=False).head(10)
top_products.plot(kind='barh', color='coral', ax=ax4)
ax4.set_title('Top 10 Products by Revenue', fontsize=14, fontweight='bold')
ax4.set_xlabel('Revenue ($)', fontsize=11)
ax4.set_ylabel('Product', fontsize=11)

# 5. Customer Segment Analysis
ax5 = plt.subplot(2, 3, 5)
segment_data = df.groupby('Customer_Segment')['Final_Price'].sum().sort_values(ascending=False)
segment_data.plot(kind='bar', color=['#1f77b4', '#ff7f0e', '#2ca02c'], ax=ax5)
ax5.set_title('Revenue by Customer Segment', fontsize=14, fontweight='bold')
ax5.set_xlabel('Customer Segment', fontsize=11)
ax5.set_ylabel('Revenue ($)', fontsize=11)
ax5.tick_params(axis='x', rotation=45)
for i, v in enumerate(segment_data.values):
    ax5.text(i, v + 5000, f'${v:,.0f}', ha='center', fontsize=9)

# 6. Payment Method Distribution
ax6 = plt.subplot(2, 3, 6)
payment_counts = df['Payment_Method'].value_counts()
payment_counts.plot(kind='bar', color='purple', ax=ax6, alpha=0.7)
ax6.set_title('Orders by Payment Method', fontsize=14, fontweight='bold')
ax6.set_xlabel('Payment Method', fontsize=11)
ax6.set_ylabel('Number of Orders', fontsize=11)
ax6.tick_params(axis='x', rotation=45)

plt.tight_layout()
plt.savefig('eda_visualizations.png', dpi=300, bbox_inches='tight')
print("✓ Visualization saved as 'eda_visualizations.png'")

# Additional visualization - Category performance over time
fig2 = plt.figure(figsize=(16, 6))

ax1 = plt.subplot(1, 2, 1)
category_monthly = df.groupby(['Month', 'Category'])['Final_Price'].sum().reset_index()
for category in df['Category'].unique():
    cat_data = category_monthly[category_monthly['Category'] == category]
    ax1.plot(cat_data['Month'], cat_data['Final_Price'], marker='o', label=category, linewidth=2)
ax1.set_title('Category Performance Over Time', fontsize=14, fontweight='bold')
ax1.set_xlabel('Month', fontsize=11)
ax1.set_ylabel('Revenue ($)', fontsize=11)
ax1.legend(loc='best', fontsize=9)
ax1.grid(True, alpha=0.3)

# Discount impact
ax2 = plt.subplot(1, 2, 2)
discount_groups = df.copy()
discount_groups['Has_Discount'] = discount_groups['Discount_Percent'] > 0
discount_analysis = discount_groups.groupby('Has_Discount')['Final_Price'].agg(['sum', 'mean', 'count'])
x = ['With Discount', 'Without Discount']
ax2.bar(x, [discount_analysis.loc[True, 'sum'], discount_analysis.loc[False, 'sum']], 
        color=['orange', 'lightblue'], alpha=0.8)
ax2.set_title('Revenue: Orders With vs Without Discount', fontsize=14, fontweight='bold')
ax2.set_ylabel('Total Revenue ($)', fontsize=11)
for i, (idx, row) in enumerate(discount_analysis.iterrows()):
    label = 'With Discount' if idx else 'Without Discount'
    ax2.text(i, row['sum'] + 10000, f"${row['sum']:,.0f}\n({int(row['count'])} orders)", 
            ha='center', fontsize=10)

plt.tight_layout()
plt.savefig('eda_advanced_visualizations.png', dpi=300, bbox_inches='tight')
print("✓ Advanced visualization saved as 'eda_advanced_visualizations.png'")

print("\nAll visualizations created successfully!")
