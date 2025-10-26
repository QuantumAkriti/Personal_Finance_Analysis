import pandas as pd
import sqlite3
import matplotlib.pyplot as plt
import seaborn as sns

# Load CSV data
df = pd.read_csv("finance.csv")

# Display basic info
print("First 5 rows:\n", df.head())
print("\nData Info:")
print(df.info())
print("\nSummary Statistics:")
print(df.describe())

# Connect to SQLite database
conn = sqlite3.connect("finance.db")
df.to_sql("transactions", conn, if_exists="replace", index=False)

# Query sample data from database
query_result = pd.read_sql("SELECT * FROM transactions LIMIT 5", conn)
print("\nSample data from database:")
print(query_result)

#  Visualization 
# 1. Transactions by Category
plt.figure(figsize=(10,6))
sns.countplot(x='category', data=df, palette='viridis')
plt.title("Transactions by Category")
plt.xlabel("Category")
plt.ylabel("Count")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("transactions_by_category.png")
plt.show()

# 2. Total Amount Spent by Category
plt.figure(figsize=(10,6))
category_amount = df.groupby('category')['amount'].sum().sort_values(ascending=False)
sns.barplot(x=category_amount.index, y=category_amount.values, palette='magma')
plt.title("Total Amount Spent by Category")
plt.xlabel("Category")
plt.ylabel("Total Amount")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("total_amount_by_category.png")
plt.show()

# 3. Spending Over Time
plt.figure(figsize=(12,6))
df['date'] = pd.to_datetime(df['date'])
df_sorted = df.sort_values('date')
sns.lineplot(x='date', y='amount', data=df_sorted)
plt.title("Spending Over Time")
plt.xlabel("Date")
plt.ylabel("Amount")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("spending_over_time.png")
plt.show()

# 4. Histogram of Amounts
plt.figure(figsize=(10,6))
sns.histplot(df['amount'], bins=30, kde=True, color='skyblue')
plt.title("Distribution of Transaction Amounts")
plt.xlabel("Amount")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig("amount_distribution.png")
plt.show()

# 5. Boxplot by Category
plt.figure(figsize=(10,6))
sns.boxplot(x='category', y='amount', data=df, palette='Set2')
plt.title("Transaction Amounts by Category")
plt.xlabel("Category")
plt.ylabel("Amount")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("boxplot_by_category.png")
plt.show()


