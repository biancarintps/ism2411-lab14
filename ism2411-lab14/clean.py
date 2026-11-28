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



# ------ Exercise 3 -----
print("Shape before:", df.shape)


df = df.dropna(subset=["order_id", "order_date"])


df["quantity_sold"] = df["quantity_sold"].fillna(df["quantity_sold"].mean())

print("Shape after:", df.shape)
print(df.isnull().sum())


# ---- Exercise 4-----
df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
print("Dates that became NaT:", df["order_date"].isnull().sum())

df["unit_price"] = df["unit_price"].str.replace("$", "", regex=False)
df["unit_price"] = df["unit_price"].str.replace(",", "", regex=False)
df["unit_price"] = df["unit_price"].astype(float)

df["quantity_sold"] = df["quantity_sold"].astype(int)

df["revenue"] = (df["unit_price"] * df["quantity_sold"]).round(2)

print(df.dtypes)