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