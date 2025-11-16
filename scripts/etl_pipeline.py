import pandas as pd
import sqlite3
from datetime import datetime

# ETL pipeline: load CSV, transform data, load into SQLite, and generate insights
df = pd.read_csv("../data/fashion_prices.csv")

# Transform
df['date'] = pd.to_datetime(df['date'])
df['month'] = df['date'].dt.month
df['year'] = df['date'].dt.year
df['price_change'] = df.groupby('product_id')['price'].diff()
df['ingested_at'] = datetime.now()

# Create Product Dimension table
product_dimension = df[['product_id', 'product_name']].drop_duplicates().reset_index(drop=True)

# Create Price Fact table
price_fact = df[['product_id', 'date', 'price', 'price_change', 'month', 'year', 'ingested_at']]

# Connect to SQLite and load tables
conn = sqlite3.connect("../database/fashion_prices.db")

# Optional: drop old tables if exist
conn.execute("DROP TABLE IF EXISTS product_dimension")
conn.execute("DROP TABLE IF EXISTS price_fact")

product_dimension.to_sql("product_dimension", conn, if_exists="replace", index=False)
price_fact.to_sql("price_fact", conn, if_exists="replace", index=False)

conn.close()
print("ETL pipeline completed successfully with Product Dimension and Price Fact tables!")

# Generate Insights
avg_price = price_fact.merge(product_dimension, on='product_id').groupby('product_name')['price'].mean().reset_index()
drop = price_fact.merge(product_dimension, on='product_id').groupby('product_name')['price_change'].sum().reset_index().sort_values('price_change')

# Print Insights
print("Average price per product:\n", avg_price)
print("Products with biggest drop:\n", drop)

# Export Insights to CSV for GitHub
avg_price.to_csv("../database/insights_avg_price.csv", index=False)
drop.to_csv("../database/insights_price_drop.csv", index=False)
print("Insights exported to CSV successfully!")
