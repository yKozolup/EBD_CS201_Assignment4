import csv
import json

sales = []
with open("global_sales.csv", "r") as file:
    reader = csv.DictReader(file)
    for row in reader:
        sales.append(dict(row))

with open("regional_tariffs.json", "r") as file:
    tariffs = json.load(file)

print(len(sales))
print(tariffs)

for row in sales:
    if row["quantity"] == "N/A":
        row["quantity"] = 0
    else:
        row["quantity"] = int(row["quantity"])

    if row["revenue"] == "N/A":
        row["revenue"] = 0.0
    else:
        row["revenue"] = float(row["revenue"])

for region in tariffs:
    if tariffs[region] == "N/A":
        tariffs[region] = 0.0
    else:
        tariffs[region] = float(tariffs[region])