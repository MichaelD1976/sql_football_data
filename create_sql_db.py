import sqlite3
import pandas as pd

# Read the CSV file
df = pd.read_csv("data.csv")

# Connect to SQLite database (will be created if not exists)
conn = sqlite3.connect("football_data.db")

# Write the DataFrame to SQL as name 'football_data'
df.to_sql("football_data", conn, if_exists="replace", index=False)

print("Database and table created successfully!")
conn.close()
