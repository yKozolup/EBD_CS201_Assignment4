import csv
import json

sales = []
with open("global_sales.csv", "r") as file:
    reader = csv.DictReader(file)
    for row in reader:
        sales.append(dict(row))

with open("regional_tariffs.json", "r") as file:
    tariffs = json.load(file)

print(len(sales))
print(tariffs)

for row in sales:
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

for row in sales:
    tariff = tariffs[row["region"]]
    row["net_profit"] = round(row["revenue"] - (row["revenue"] * (tariff / 100)), 2)

with open("cleaned_sales_updated.csv", "w", newline="") as file:
    fieldnames = ["transaction_id", "date", "region", "product_category", "quantity", "revenue", "net_profit"]
    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    for row in sales:
        writer.writerow(row)

category_profit = {}
for row in sales:
    category = row["product_category"]
    if category not in category_profit:
        category_profit[category] = 0.0
    category_profit[category] += row["net_profit"]

for category in category_profit:
    category_profit[category] = round(category_profit[category], 2)

values = list(category_profit.values())
average_profit = sum(values)/len(values)

top_categories = dict(filter(lambda x: x[1] > average_profit, category_profit.items()))

top_categories = dict(sorted(top_categories.items(), key=lambda x: x[1], reverse=True))

with open("top_categories.json", "w") as file:
    json.dump(top_categories, file, indent=4)