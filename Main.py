import pandas as pd
import csv
import json

with open('global_sales.csv', 'r') as file:
    csvshka = csv.reader(file)

with open('regional_tariffs.json', 'r') as file:
    jsonchik = json.load(file)



