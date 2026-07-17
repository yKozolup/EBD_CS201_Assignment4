import csv
import json

with open("global_sales.csv", "r", encoding="utf-8") as file:
    list_of_dictionaries = list(csv.DictReader(file))

with open("regional_tariffs.json", "r", encoding="utf-8") as file:
    dictionary = json.load(file)

