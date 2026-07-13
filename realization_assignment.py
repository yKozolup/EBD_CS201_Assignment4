import csv
with open("global_sales.csv", "r", encoding="UTF-8") as csvfile:
    list_of_dictionaries = list(csv.DictReader(csvfile))

import json
with open("regional_tariffs.json", "r", encoding="UTF-8") as jsonfile:
    dictionary = json.load(jsonfile)

for data in list_of_dictionaries:
    try:
        data["quantity"] = int(data["quantity"])
    except:
        data["quantity"] = 0
    try:
        data["revenue"] = float(data["revenue"])
    except:
        data["revenue"] = 0

for value in dictionary:
    try:
        dictionary[value] = float(dictionary[value])
    except:
        dictionary[value] = 0


