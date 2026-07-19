import pandas as pd
import matplotlib.pyplot as plt
import csv
import json

with open("global_sales.csv", "r", encoding="utf-8") as csvfile:
    list_of_dictionaries = list(csv.DictReader(csvfile))

with open("regional_tariffs.json", "r", encoding="utf-8") as jsonfile:
    regional_tariffs = json.load(jsonfile)



