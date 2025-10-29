# E-Commerce Sales Data - Exploratory Data Analysis

## Project Overview
This project performs a comprehensive Exploratory Data Analysis (EDA) on e-commerce sales data to uncover insights about customer behavior, sales trends, and business performance. The analysis focuses on understanding revenue patterns, customer segments, product performance, and regional variations.

## Dataset Description
The dataset contains **4,373 order records** spanning from **January 2024 to October 2024** (10 months).

### Features:
- **Order_ID**: Unique identifier for each order
- **Order_Date**: Date when the order was placed
- **Category**: Product category (Electronics, Clothing, Home & Kitchen, Books, Sports)
- **Product**: Specific product name
- **Unit_Price**: Price per unit of the product
- **Quantity**: Number of items ordered
- **Total_Price**: Price before discount
- **Discount_Percent**: Percentage discount applied
- **Discount_Amount**: Dollar amount of discount
- **Final_Price**: Final price after discount
- **Customer_Segment**: Customer type (Regular, Premium, New)
- **Region**: Geographic region (North, South, East, West)
- **Payment_Method**: Payment method used (Credit Card, Debit Card, UPI, Cash on Delivery)
- **Shipping_Method**: Shipping option selected (Standard, Express, Same Day)

## Project Structure
```
ecommerce-sales-eda/
│
├── ecommerce_sales_data.csv          # Dataset
├── eda_analysis.py                   # Main EDA script
├── create_visualizations.py          # Visualization script
├── README.md                         # This file
├── eda_visualizations.png            # Generated charts
└── eda_advanced_visualizations.png   # Additional charts
```

## Key Analysis Performed

### 1. Data Quality Assessment
- Checked for missing values
- Validated data types
- Verified data consistency

### 2. Sales Performance Analysis
- Total revenue calculation
- Average order value
- Sales trends over time
- Monthly revenue patterns

### 3. Product Analysis
- Category-wise revenue breakdown
- Top-performing products
- Product quantity analysis

### 4. Customer Analysis
- Customer segment distribution
- Average order value by segment
- Purchase patterns by customer type

### 5. Regional Analysis
- Sales distribution across regions
- Regional performance comparison
- Geographic insights

### 6. Business Metrics
- Discount impact on sales
- Payment method preferences
- Shipping method distribution

## How to Run the Project

### Prerequisites
```bash
pip install pandas numpy matplotlib seaborn
```

### Step 1: Run the EDA Analysis
```bash
python eda_analysis.py
```
This will output comprehensive statistics and insights to the console.

### Step 2: Generate Visualizations
```bash
python create_visualizations.py
```
This will create visualization files showing various aspects of the data.

## Key Insights

### Revenue Analysis
- **Total Revenue**: Approximately $1.3M+ over 10 months
- **Average Order Value**: ~$315
- **Total Orders**: 4,373

### Category Performance
- Electronics leads in revenue due to higher price points
- Clothing and Sports show consistent performance
- Books and Home & Kitchen categories provide steady revenue

### Customer Behavior
- Regular customers form the largest segment
- Premium customers have higher average order values
- Payment preference: Credit Card and UPI are most popular

### Seasonal Trends
- Monthly sales trends show growth patterns
- Certain months show peak performance
- Consistent order volumes throughout the period

### Discount Strategy
- ~25% of orders include discounts
- Discounts range from 5% to 30%
- Discount strategy effectively drives sales

## Visualizations Included

1. **Revenue by Category**: Bar chart showing which categories generate the most revenue
2. **Monthly Sales Trend**: Line chart depicting sales patterns over time
3. **Regional Distribution**: Pie chart showing sales across different regions
4. **Top 10 Products**: Horizontal bar chart of best-selling products
5. **Customer Segment Analysis**: Bar chart comparing segments
6. **Payment Method Distribution**: Bar chart of payment preferences
7. **Category Performance Over Time**: Line chart tracking categories monthly
8. **Discount Impact**: Comparison of orders with and without discounts

## Business Recommendations

1. **Focus on Electronics**: High-revenue category deserves marketing investment
2. **Premium Customer Engagement**: Target high-value customers with exclusive offers
3. **Regional Strategy**: Optimize inventory based on regional performance
4. **Payment Options**: Maintain diverse payment methods for customer convenience
5. **Discount Optimization**: Continue strategic discount campaigns
6. **Seasonal Planning**: Stock inventory based on monthly trends

## Technical Skills Demonstrated

- **Python Programming**: Data manipulation and analysis
- **Pandas**: Data cleaning, transformation, and aggregation
- **Data Visualization**: Matplotlib and Seaborn for insights
- **Statistical Analysis**: Descriptive statistics and trend analysis
- **Business Intelligence**: Translating data into actionable insights

## Future Enhancements

- Predictive modeling for sales forecasting
- Customer segmentation using clustering
- Product recommendation system
- Cohort analysis for customer retention
- Time series analysis for demand forecasting

## Author
**Manas Misra** 