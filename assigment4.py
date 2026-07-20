import csv
import json
with open("global_sales.csv", "r", encoding="utf-8") as sales_file:
    sales_data = list(csv.DictReader(sales_file))
with open("regional_tariffs.json", "r", encoding="utf-8") as sales_file:
    tariffs = json.load(sales_file)