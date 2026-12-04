import csv
import json


with open("global_sales.csv", "r", encoding="utf-8") as file:
    global_sales = list((csv.DictReader(file)))
with open("regional_tariffs.json", "r", encoding="utf-8") as file:
    regional_tariffs = dict(json.load(file))

for tran in global_sales:
    if tran["quantity"] == "N/A":
        tran["quantity"] = 0
    if tran["revenue"] == "N/A":
        tran["revenue"] = 0
    tran["revenue"] = float(tran["revenue"])
    tran["quantity"] = float(tran["quantity"])

for region in regional_tariffs:
    if regional_tariffs[region] == "N/A":
        regional_tariffs[region] = 0

for tran in global_sales:
    tran["net_profit"] = tran["revenue"] - (tran["revenue"]*regional_tariffs[tran["region"]]/100)

with open("global_sales_updated.csv", "w", encoding="utf-8", newline="") as file:
    columns = list(global_sales[0].keys())
    writer = csv.DictWriter(file, fieldnames=columns)
    writer.writeheader()
    writer.writerows(global_sales)