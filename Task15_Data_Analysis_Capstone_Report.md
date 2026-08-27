# Task 15 – Data Analysis Capstone Project Report

## 1. Executive Summary
This project applies a complete data-analysis workflow to the UCI Online Retail II dataset. The analysis focuses on revenue, orders, products, countries, customer value, timing of sales, and returns.

## 2. Business Problem
An online retailer needs to understand sales performance and customer behavior so that it can improve inventory planning, marketing allocation, customer retention, and return management.

## 3. Dataset
The project uses the public UCI Online Retail II dataset. The raw dataset is intentionally not stored in this repository to keep the GitHub submission lightweight. The notebook downloads it automatically.

## 4. Data Preparation
The workflow:
- removes duplicate records;
- converts invoice dates to datetime;
- converts quantity and price to numeric values;
- removes rows missing essential transaction fields;
- creates Revenue = Quantity × Price;
- identifies returns using cancellation invoices and negative quantities;
- creates a positive-sales dataset for performance analysis.

## 5. KPIs
The notebook calculates:
- Total Revenue
- Number of Orders
- Number of Customers
- Units Sold
- Average Order Value
- Return Transaction Rate

## 6. Exploratory Data Analysis
Ten visualizations are included:
1. Monthly Revenue
2. Top 10 Countries by Revenue
3. Top 10 Products by Revenue
4. Top 10 Products by Units Sold
5. Revenue Distribution
6. Quantity vs Price
7. Revenue by Weekday
8. Revenue by Hour
9. Customer Revenue Distribution
10. Numeric Correlation Matrix

## 7. Customer Analysis
Customers are ranked by total revenue, number of orders, units purchased, and last purchase date. The top-customer contribution is calculated to identify concentration and retention opportunities.

## 8. Return Analysis
Returned transactions are isolated and products with high returned-unit volumes are identified for further investigation.

## 9. Business Recommendations
1. Keep high-revenue products adequately stocked.
2. Build loyalty and retention campaigns for high-value customers.
3. Use time-based revenue patterns to plan promotions and staffing.
4. Investigate products with unusually high return volumes.
5. Review extreme price and quantity records for possible anomalies.
6. Compare country performance before allocating marketing resources.

## 10. Conclusion
The project demonstrates practical skills in data cleaning, preprocessing, exploratory analysis, visualization, customer segmentation by value, return analysis, and business insight generation.

> **Important:** Run the notebook to populate the exact KPI values and charts from the live dataset before exporting the final report to PDF.
