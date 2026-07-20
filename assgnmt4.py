import csv
import json

sales_data = []
with open("global_sales.csv", "r", encoding="utf-8") as csvfile:
    reader = csv.DictReader(csvfile)

    for row in reader:
        sales_data.append(row)

with open("regional_tariffs.json", "r", encoding="utf-8") as jsonfile:
    tariffs = json.load(jsonfile)


print(f"First note CSV {sales_data[0]}")
print(f"Tariffs: {tariffs}")
