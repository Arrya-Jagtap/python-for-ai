import os
import pandas as pd
from helpers import calculate_total, foramt_currency

# print("Current Directory", os.getcwd())

# Check if data file exists
data_path = "data/sales.csv"

#Check if sales path exist or not
if os.path.exists(data_path):
    print(f"Path exists {data_path}")
else:
    print(f"{data_path} not exists")

# Read a csv file then save it to excel or csv.

df = pd.read_csv("data/sales.csv")
# print(df)

# Calculate totals for each row
totals =[]
for index, row in df.iterrows():
    total = calculate_total(row["price"], row["quantity"])
    totals.append(total)

df["total_function"] = totals

# 0 represents row & 1 represent col
print(f"{df.shape[0]} rows {df.shape[1]} columns")

df["total"] =df["price"] * df["quantity"]
print(df)
# os.makedirs("output")

df.to_csv("output/sales_total.csv", index = False)
df.to_json("output/sales_total.json", orient = "records")
df.to_excel("output/sales_total.xlsx", index = False)