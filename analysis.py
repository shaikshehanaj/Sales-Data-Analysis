import pandas as pd
import matplotlib.pyplot as plt

# 1. Load dataset
df = pd.read_csv("sales_data.csv")

print("===== DATA PREVIEW =====")
print(df.head())

# 2. Basic information
print("\n===== DATA INFO =====")
print(df.info())

# 3. Convert Date column to datetime
df['Date'] = pd.to_datetime(df['Date'])

# 4. Total sales and profit
total_sales = df['Sales'].sum()
total_profit = df['Profit'].sum()

print("\nTotal Sales:", total_sales)
print("Total Profit:", total_profit)

# 5. Sales by Category
category_sales = df.groupby('Category')['Sales'].sum()
print("\n===== SALES BY CATEGORY =====")
print(category_sales)

# 6. Sales by Region
region_sales = df.groupby('Region')['Sales'].sum()
print("\n===== SALES BY REGION =====")
print(region_sales)

# 7. Top selling products
top_products = df.groupby('Product')['Sales'].sum().sort_values(ascending=False)
print("\n===== TOP SELLING PRODUCTS =====")
print(top_products)

# 8. Visualization - Sales by Category
plt.figure()
category_sales.plot(kind='bar')
plt.title("Sales by Category")
plt.xlabel("Category")
plt.ylabel("Total Sales")
plt.tight_layout()
plt.show()

# 9. Visualization - Sales by Region
plt.figure()
region_sales.plot(kind='bar')
plt.title("Sales by Region")
plt.xlabel("Region")
plt.ylabel("Total Sales")
plt.tight_layout()
plt.show()
