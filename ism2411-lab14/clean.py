# ---- Exercise 1-----
import pandas as pd

df = pd.read_csv("data/messy_sales.csv")

df.info()
print(df.isnull().sum())

"""
Data quality issues observed:
1. Customer ID is missing 362 values.
2. Unit Price is a string (str) but should be a float because of the "$" signs.
3. Order Date is a string (str) but should be a datetime and it's missing 25 values.
"""

# ---- Exercise 2 -----
df.columns = df.columns.str.lower().str.replace(" ", "_")
print(df.columns.tolist())