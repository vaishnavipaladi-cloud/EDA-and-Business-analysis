import pandas as pd
import sqlite3

df = pd.read_excel('Customer_sales_dataset_EDA.xlsx', sheet_name='Customer_Sales')
conn = sqlite3.connect(':memory:')
df.to_sql('sales', conn, index=False, if_exists='replace')

queries = {
"Top 5 products by revenue": """
    SELECT Product, SUM(Total_Sales) AS Revenue
    FROM sales GROUP BY Product ORDER BY Revenue DESC LIMIT 5
""",
"Monthly sales trend": """
    SELECT strftime('%Y-%m', Purchase_Date) AS Month, SUM(Total_Sales) AS Revenue
    FROM sales GROUP BY Month ORDER BY Month
""",
"Revenue by city": """
    SELECT City, SUM(Total_Sales) AS Revenue
    FROM sales GROUP BY City ORDER BY Revenue DESC
""",
"Revenue by category and gender": """
    SELECT Category, Gender, SUM(Total_Sales) AS Revenue
    FROM sales GROUP BY Category, Gender
""",
"Top 5 customers by spend": """
    SELECT Customer_Name, SUM(Total_Sales) AS Total_Spend
    FROM sales GROUP BY Customer_Name ORDER BY Total_Spend DESC LIMIT 5
""",
"Average order value by category": """
    SELECT Category, AVG(Total_Sales) AS Avg_Order_Value
    FROM sales GROUP BY Category
""",
"Quantity sold per product": """
    SELECT Product, SUM(Quantity) AS Total_Qty
    FROM sales GROUP BY Product ORDER BY Total_Qty DESC
"""
}

for name, q in queries.items():
    print(f"\n--- {name} ---")
    print(pd.read_sql_query(q, conn))