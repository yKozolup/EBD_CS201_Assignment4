import csv
import json

with open("global_sales.csv", "r", encoding="utf-8") as csvfile:
    csv_datalist = csv.DictReader(csvfile)

with open("regional_tariffs.json", "r", encoding="utf-8") as jsonfile:
    json_dict = json.load(jsonfile)

