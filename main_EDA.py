import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_excel('Customer_sales_dataset_EDA.xlsx', sheet_name='Customer_Sales')
print(df.head())
# Basic info
print(df.info())
print(df.describe())

# Categorical counts
print(df['Category'].value_counts())
print(df['City'].value_counts())
print(df['Gender'].value_counts())

# Histograms
df[['Quantity', 'Unit_Price', 'Total_Sales']].hist(figsize=(10,6))
plt.tight_layout()
plt.savefig('histograms.png')
plt.show()

# Bar chart - Category
df['Category'].value_counts().plot(kind='bar', title='Sales Count by Category')
plt.tight_layout()
plt.savefig('category_bar.png')
plt.show()
# Correlation heatmap
plt.figure(figsize=(6,4))
sns.heatmap(df[['Quantity','Unit_Price','Total_Sales']].corr(), annot=True, cmap='coolwarm')
plt.title('Correlation Heatmap')
plt.tight_layout()
plt.savefig('correlation_heatmap.png')
plt.show()

# Scatter: Unit_Price vs Total_Sales by Category
plt.figure(figsize=(8,5))
sns.scatterplot(data=df, x='Unit_Price', y='Total_Sales', hue='Category')
plt.title('Unit Price vs Total Sales')
plt.tight_layout()
plt.savefig('scatter_price_sales.png')
plt.show()

# Pair plot
sns.pairplot(df[['Quantity','Unit_Price','Total_Sales','Category']], hue='Category')
plt.savefig('pairplot.png')
plt.show()

# Monthly sales trend
df['Purchase_Date'] = pd.to_datetime(df['Purchase_Date'])
df['Month'] = df['Purchase_Date'].dt.to_period('M')
monthly_sales = df.groupby('Month')['Total_Sales'].sum()
monthly_sales.plot(kind='line', marker='o', title='Monthly Sales Trend')
plt.tight_layout()
plt.savefig('monthly_trend.png')
plt.show()