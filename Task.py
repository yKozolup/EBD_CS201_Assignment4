import csv
import json
sales_data = []
with open("global_sales.csv", "r", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        sales_data.append(row)
with open("regional_tariffs.json", "r", encoding="utf-8") as f:
    regional_tariffs = json.load(f)



