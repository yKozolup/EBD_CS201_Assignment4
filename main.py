import csv
import json

with open("global_sales.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    ql_sales = []
    for row in reader:
        ql_sales.append(row)
with  open("regional_tariffs.json", "r", encoding="utf-8") as file:
    regional_tariffs = json.load(file)

