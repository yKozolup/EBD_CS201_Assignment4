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



avg_profit = sum(category_profit.values()) / len(category_profit)
print(f"Average profit: {avg_profit:.2f}")
filtered_categories = [(category, profit) for category, profit in category_profit.items() if profit > avg_profit]
sorted_categories = sorted(filtered_categories, key=lambda x: x[1], reverse=True)
top_categories = dict(sorted_categories)
print("Top categories by profit:")
for category, profit in top_categories.items():
    print(f"{category}: {profit:.2f}")


print("Net profit for each category:")
for category, profit in category_profit.items():
    print(f"{category}: {profit:.2f}")
print(f"First note net_profit {sales_data[0]}")
print(f"Tariffs: {tariffs}")
