import csv
import json

with open("global_sales.csv", "r", encoding="utf-8") as file:
    global_sales_data = list(csv.DictReader(file))

with open("regional_tariffs.json", "r", encoding="utf-8") as file:
    regional_tariffs_data = json.load(file)

for elem in global_sales_data:
    try:
        elem["quantity"] = float(elem["quantity"])
    except ValueError:
        elem["quantity"] = 0
        elem["quantity"] = float(elem["quantity"])

    try:
        elem["revenue"] = float(elem["revenue"])
    except ValueError:
        elem["revenue"] = 0
        elem["revenue"] = float(elem["revenue"])

for key,value in regional_tariffs_data.items():
    try:
        regional_tariffs_data[key] = float(regional_tariffs_data[key])
    except ValueError:
        regional_tariffs_data[key] = 0
        regional_tariffs_data[key] = float(regional_tariffs_data[key])

for elem in global_sales_data:
    elem["net_profit"] = round(elem["revenue"] - (elem["revenue"]*(regional_tariffs_data[elem["region"]])/100), 3)

columns = global_sales_data[0].keys()

with open("cleaned_sales_updated.csv", "w", encoding="utf-8", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=columns)
    writer.writeheader()
    writer.writerows(global_sales_data)

