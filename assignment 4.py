import csv
import json

with open("global_sales.csv", "r", encoding="utf-8") as file:
    reader = list(csv.DictReader(file))
    for row in reader:
        if row["quantity"] == "N/A":
            row["quantity"] = 0
        else:
            row["quantity"] = int(row["quantity"])

        if row["revenue"] == "N/A":
            row["revenue"] = 0
        else:
            row["revenue"] = float(row["revenue"])
    print(reader)

with open("regional_tariffs.json", "r", encoding="utf-8") as file:
    regional_tariffs = json.load(file)
    for region in regional_tariffs:
        if regional_tariffs[region] == "N/A":
            regional_tariffs[region] = 0
        else:
            regional_tariffs[region]= float(regional_tariffs[region])
    print(regional_tariffs)