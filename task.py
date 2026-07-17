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
    float(tran["revenue"])
    float(tran["quantity"])
print(global_sales)