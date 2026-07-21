import csv
import json

with open("global_sales.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    data_gs = list(reader)


with open("regional_tariffs.json", "r", encoding="utf-8") as file:
    data_rf = json.load(file)
