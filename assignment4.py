import csv
import json

sales = []
tariffs = {}

with open("global_sales.csv", "r", encoding = "utf-8") as file:
    reader = csv.DictReader(file)
    for row in reader:
        sales.append(row)

with open("regional_tariffs.json", "r", encoding = "utf-8") as file:
    reg_tariffs = json.load(file)
    for reg, tariff in reg_tariffs.items():
        tariffs[reg] = tariff

for sale in sales:
    try:
        sale["quantity"] = int(sale["quantity"])
    except ValueError:
        sale["quantity"] = 0
    try:
        sale["revenue"] = float(sale["revenue"])
    except ValueError:
        sale["revenue"] = 0

for region in tariffs:
    try:
        tariffs[region] = float(tariffs[region])
    except ValueError:
        tariffs[region] = 0

for sale in sales:
    revenue = sale["revenue"]
    if sale["region"] in tariffs:
        tariff = tariffs[sale["region"]]
        sale["net_profit"] = revenue - (revenue * (tariff / 100))
        sale["net_profit"] = round(sale["net_profit"], 2)

with open("cleaned_sales_updated.csv", "w", encoding = "utf-8", newline = '') as file:
    writer = csv.DictWriter(file, fieldnames = sales[0].keys())
    writer.writeheader()
    writer.writerows(sales)






