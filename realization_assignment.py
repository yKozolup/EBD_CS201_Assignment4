import csv
with open("global_sales.csv", "r", encoding="UTF-8") as csvfile:
    list_of_dictionaries = list(csv.DictReader(csvfile))

import json
with open("regional_tariffs.json", "r", encoding="UTF-8") as jsonfile:
    dictionary = json.load(jsonfile)


