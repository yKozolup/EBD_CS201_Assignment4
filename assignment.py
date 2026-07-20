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
#Data updating
for d in data:
    region=d['region']
    tariff=regional_tariffs[region]
    d['net_profit']=d['revenue']-(d['revenue']*(tariff/100))
fieldnames=('transaction_id','date','region','product_category','quantity','revenue','net_profit')
with open('cleaned_sales_updated.csv', 'w', encoding='utf-8', newline='') as file:
    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(data)
#Analytics
category_profit={}
for d in data:
    category=d['product_category']
    profit=d['net_profit']
    if category not in category_profit:
        category_profit[category]=0.0
    category_profit[category]+=profit
average_profit=sum(category_profit.values())/len(category_profit)
top_categories={category: profit for category, profit in category_profit.items() if profit>average_profit}
sorted_top_tuples=sorted(top_categories.items(), key=lambda i: i[1], reverse=True)
sorted_top_categories=dict(sorted_top_tuples)
with open('top_categories.json', 'w', encoding='utf-8') as file:
    json.dump(sorted_top_categories, file, indent=4, ensure_ascii=False)
