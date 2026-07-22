import csv
import json
#2
sales_data = []
with open("global_sales.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    for row in reader:
        sales_data.append(row)
with open("regional_tariffs.json", "r", encoding="utf-8") as file:
    regions_data = json.load(file)
#3
for row in sales_data:
    if row["quantity"] == "N/A":
        row["quantity"] = 0
    else:
        row["quantity"] = float(row["quantity"])
for row in sales_data:
    if row["revenue"] == "N/A":
        row["revenue"] = 0
    else:
        row["revenue"] = float(row["revenue"])
for region in regions_data:
    if regions_data[region] == "N/A":
        regions_data[region] = 0
    else:
        regions_data[region] = int(regions_data[region])
#4
for region in sales_data:
    tariff = regions_data[region["region"]]
    revenue = region["revenue"]
    net_profit = revenue - (revenue * (tariff / 100))
    region["net_profit"] = net_profit
#5
with open("cleaned_sales_updated.csv", "w", encoding="utf-8", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=sales_data[0].keys())
    writer.writeheader()
    writer.writerows(sales_data)
#6




