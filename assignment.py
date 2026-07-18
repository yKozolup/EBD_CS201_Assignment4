import csv
import json
import pandas as pd
import matplotlib.pyplot as plt
with open('global_sales.csv', mode='r', encoding='utf-8') as file:
    reader = csv.DictReader(file)
    data = list(reader)
with open('regional_tariffs.json', mode='r', encoding='utf-8') as file:
    regional_tariffs = json.load(file)
