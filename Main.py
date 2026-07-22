import json
import csv
import matplotlib.pyplot as plt
import pandas as pd

def clean_data(value):
    if value == "N/A":
        return 0.0
    else:
        return float(value)

sales = []
with open("global_sales.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    for row in reader:
        sales.append(row)


with open("regional_tariffs.json", "r", encoding="utf-8") as file:
    tariffs = json.load(file)

for row in sales:
    row["quantity"] = clean_data(row["quantity"])
    row["revenue"] = clean_data(row["revenue"])

for region, tariff in tariffs.items():
    tariffs["region"] = clean_data(tariff)
    




