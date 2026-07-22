import csv
import json
import pandas as pd
import matplotlib.pyplot as plt

with open('regional_tariffs.json','r') as file:
    regional_tariffs = json.load(file)

global_sales=[]
with open('global_sales.csv', 'r') as file:
    csvshka = csv.DictReader(file)

    header = csvshka.fieldnames
    header.append('net_profit')

    for row in csvshka:
        if row['revenue']=='N/A':
            row['revenue']=0
        if row['quantity']=='N/A':
            row['quantity']=0
        row['revenue']=float(row['revenue'])
        row['quantity']=float(row['quantity'])
        if row['region']=='Unknown_Region':
            tariff=0
        else:
            tariff=float(regional_tariffs[row['region']])
        row['net_profit']=round(row['revenue']*(1-tariff/100),2)
        global_sales.append(row)

with open('cleaned_sales_updated.csv', 'w',newline='') as file:
    writer = csv.DictWriter(file, fieldnames=header)
    writer.writeheader()
    writer.writerows(global_sales)


category_data = []
ne_konchena_csvshka=[]
with open('cleaned_sales_updated.csv', 'r') as file:
    csvshka = csv.DictReader(file)
    for row in csvshka:
        ne_konchena_csvshka.append(row)
cvuc=[]
for row in ne_konchena_csvshka:
    if row['product_category'] not in cvuc:
        cvuc.append(row['product_category'])
for c in cvuc:
    yay={
        'category':c,
        'net_profit':sum(float(row['net_profit']) for row in ne_konchena_csvshka if row['product_category']==c)
    }
    category_data.append(yay)

filtered_category_data = [c for c in category_data if c['net_profit']>sum(j['net_profit'] for j in category_data)/len(category_data)]

sorted_category_data = sorted(filtered_category_data, key=lambda k: k['net_profit'], reverse=True)
print(sorted_category_data)
with open('top_categories.json', 'w') as file:
    json.dump(sorted_category_data, file, indent=4)

df=pd.DataFrame(sorted_category_data)
print(df)

fd=plt.bar(df['category'],df['net_profit'])
plt.show()