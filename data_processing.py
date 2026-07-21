import csv
import json

with open("global_sales.csv", "r", encoding="utf-8") as csvfile:
    csv_datalist = csv.DictReader(csvfile)

with open("regional_tariffs.json", "r", encoding="utf-8") as jsonfile:
    json_dict = json.load(jsonfile)

for sale in csv_datalist:
    if sale["quantity"] == "N/A":
        sale["quantity"] = 0
    if sale["revenue"] == "N/A":
        sale["revenue"] = 0
sale["quantity"] = int(sale["quantity"])
sale["revenue"] = float(sale["revenue"])
