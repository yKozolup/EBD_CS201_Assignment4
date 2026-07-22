import json
import csv
import matplotlib.poplot as plt
import pandas as pd


sales = []
with open("global_sales.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    for row in reader:
        sales.append(row)

with open("regional_tariffs.json", "r", encoding="utf-8") as file:
    tariffs = json.load(file)

