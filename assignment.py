import csv
import json
import pandas as pd
import matplotlib.pyplot as plt
with open('global_sales.csv', mode='r', encoding='utf-8') as file:
    reader = csv.DictReader(file)
    data = list(reader)
with open('regional_tariffs.json', mode='r', encoding='utf-8') as file:
    regional_tariffs = json.load(file)
#Data cleaning
for d in data:
    if d['quantity']=="N/A":
        d['quantity']=0
    else:
        d['quantity']=int(d['quantity'])

    if d['revenue']=="N/A":
        d['revenue']=0.0
    else:
        d['revenue']=float(d['revenue'])

for region in regional_tariffs:
    if regional_tariffs[region]=='N/A':
        regional_tariffs[region]=0.0
    else:
        regional_tariffs[region]=float(regional_tariffs[region])
