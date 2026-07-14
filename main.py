import json
import csv

with open('regional_tariffs.json', 'r', encoding='utf8') as file:
    dictionary = json.load(file)


with open('global_sales.csv', 'r', encoding='utf8') as file:
    list_of_dictionarie = list(csv.DictReader(file))


