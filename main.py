import csv
import json


global_sales = []
regional_tariffs = {}

# витяг даних
with open("global_sales.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    for row in reader:
        global_sales.append (row)


with open("regional_tariffs.json", "r", encoding="utf-8") as file:
    regional_tariffs = json.load(file)

# очищення від N/A та переведення в числа
for row in global_sales:
    if row['quantity'] == "N/A":
        row['quantity'] = 0
    row['quantity'] = int(row['quantity'])
    if row['revenue'] == "N/A":
        row['revenue'] = 0
    row['revenue'] = float(row['revenue'])

for region in regional_tariffs:
    if regional_tariffs[region] == "N/A":
        regional_tariffs[region] = 0

print(regional_tariffs)