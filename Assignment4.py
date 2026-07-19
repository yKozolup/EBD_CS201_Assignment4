import csv
import json
import pandas as pd
import matplotlib.pyplot as plt

sales = []

with open("global_sales.csv", "r", encoding="UTF-8") as file:
    reader = csv.DictReader(file)

    for row in reader:
        sales.append(row)

with open("regional_tariffs.json", "r", encoding="UTF-8") as file:
    tariffs = json.load(file)