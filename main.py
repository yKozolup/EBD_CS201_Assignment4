import csv
import json

with open("global_sales.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    ql_sales = []
    for row in reader:
        ql_sales.append(row)
with  open("regional_tariffs.json", "r", encoding="utf-8") as file:
    regional_tariffs = json.load(file)


for transaction in ql_sales:
    if transaction["quantity"] == "N/A":
        transaction["quantity"] = 0
    if transaction["revenue"] == "N/A":
        transaction["revenue"] = 0
    transaction["quantity"] = int(transaction["quantity"])
    transaction["revenue"] = float(transaction["revenue"])


for region, tariff in regional_tariffs.items():
    if tariff == "N/A":
        regional_tariffs[region] = 0

