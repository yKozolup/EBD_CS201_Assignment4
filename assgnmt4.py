import csv
import json

from unicodedata import category

sales_data = []
with open("global_sales.csv", "r", encoding="utf-8") as csvfile:
    reader = csv.DictReader(csvfile)

    for row in reader:
        sales_data.append(row)

with open("regional_tariffs.json", "r", encoding="utf-8") as jsonfile:
    tariffs = json.load(jsonfile)

for row in sales_data:
    if row["quantity"] == "N/A":
        row["quantity"] = 0
    else:
        row["quantity"] = int(row["quantity"])

    if row["revenue"] == "N/A":
        row["revenue"] = 0.0
    else:
        row["revenue"] = float(row["revenue"])

for region in tariffs:
    if tariffs[region] == "N/A":
        tariffs[region] = 0.0
    else:
        tariffs[region] = float(tariffs[region])

#Net profit calculations
for row in sales_data:
    tariff = tariffs[row["region"]]
    net_profit = row["revenue"] - (row["revenue"] * (tariff/100))
    row["net_profit"] = round(net_profit, 2)

#Saving the updated array
with open("cleaned_sales_updated.csv", "w", newline="", encoding="utf-8") as csvfile:
    fieldnames = [
        "transaction_id",
        "date",
        "region",
        "product_category",
        "quantity",
        "revenue",
        "net_profit",
    ]

    writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(sales_data)


#Net profit for each category
category_profit = {}
for row in sales_data:
    category = row["product_category"]
    profit = row["net_profit"]

    if category not in category_profit:
        category_profit[category] = 0

    category_profit[category] += profit

print("Net profit for each category:")
for category, profit in category_profit.items():
    print(category, ":", round(profit, 2))


print(f"First note net_profit {sales_data[0]}")

print(f"Tariffs: {tariffs}")
