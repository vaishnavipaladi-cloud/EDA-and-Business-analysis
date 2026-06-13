# Customer Sales Data Analysis (EDA + SQL)

## Project Overview

This project performs Exploratory Data Analysis (EDA) and SQL-based analysis on a customer sales dataset. The objective is to understand customer purchasing behavior, sales trends, product performance, and revenue distribution across different categories, cities, and customer segments.

## Dataset Information

The dataset contains customer sales records with details such as:

* Customer ID
* Customer Name
* Gender
* City
* Category
* Product
* Quantity
* Unit Price
* Total Sales
* Purchase Date

## Technologies Used

* Python
* Pandas
* Matplotlib
* Seaborn
* SQLite

## Exploratory Data Analysis (EDA)

The following analyses were performed:

### Data Exploration

* Dataset overview using `head()`
* Data types and missing value inspection
* Statistical summary using `describe()`

### Categorical Analysis

* Category distribution
* City distribution
* Gender distribution

### Visualizations

* Histograms for Quantity, Unit Price, and Total Sales
* Category-wise sales bar chart
* Correlation heatmap
* Unit Price vs Total Sales scatter plot
* Pair plot analysis
* Monthly sales trend analysis

## SQL Analysis

The dataset was loaded into SQLite and the following queries were executed:

1. Top 5 Products by Revenue
2. Monthly Sales Trend
3. Revenue by City
4. Revenue by Category and Gender
5. Top 5 Customers by Total Spend
6. Average Order Value by Category
7. Quantity Sold per Product

## Key Insights

* Sales performance varies across product categories.
* Revenue distribution differs among cities.
* Customer spending patterns can be identified through SQL analysis.
* Product-level revenue analysis helps identify best-selling products.
* Monthly trend analysis reveals sales fluctuations over time.
* Correlation analysis helps understand relationships between Quantity, Unit Price, and Total Sales.

## Generated Visualizations

The project generates the following output files:

* histograms.png
* category_bar.png
* correlation_heatmap.png
* scatter_price_sales.png
* pairplot.png
* monthly_trend.png

## Project Structure

├── Customer_sales_dataset_EDA.xlsx
├── main_EDA.py
├── sql.py
├── histograms.png
├── category_bar.png
├── correlation_heatmap.png
├── scatter_price_sales.png
├── pairplot.png
├── monthly_trend.png
└── README.md

## Conclusion

This project demonstrates the use of Python, Data Visualization, and SQL for analyzing sales data. The insights obtained can support business decision-making by identifying sales trends, customer behavior patterns, and high-performing products.
