#1) Filling the missing quantity_sold with the mean felt the most unclear to me. The mean isn't a real order amount so I'd want to know why the values were missing before deciding whether to fill or drop them.
#2) Yes, I think someone who didn't know the dataset would understand my comments because they explain why I made each decision. Maybe I would add more comments explaining why and what I did. 
#3) I didn't expect the 9,999 in quantity_sold because the median was only 3. Those rows made the average revenue look much higher than it really was.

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



# ---- Exercise 5 ------
print("Duplicate rows:", df.duplicated().sum())

df = df.drop_duplicates()

print("Shape after:", df.shape)

# ---- Exercise 6 -----
print(df.describe())

# Suspicious statistics:
# - quantity_sold has a max of 9,999 but the median is only 3 so someone probably typed a placeholder.
# - revenue has a min of -3,268. This is probably a return where money went back to the customer since its negative.
# - revenue has a mean of 441 but a median of 145 this shows that a few large orders pull the mean up.

# A quantity_sold of 9,999 is a placeholder not a real order so I dropped those rows.
df = df[df["quantity_sold"] != 9999]

print(df.describe())
print("Shape after:", df.shape)


# ---- Exercise 7 -----
df.to_csv("data/clean_sales.csv", index=False)

check = pd.read_csv("data/clean_sales.csv")
check.info()

check = pd.read_csv("data/clean_sales.csv", parse_dates=["order_date"])
check.info()