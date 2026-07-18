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

