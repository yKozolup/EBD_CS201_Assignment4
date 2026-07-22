import csv
import json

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
print(global_sales)

with open('cleaned_sales_updated.csv', 'w',newline='') as file:
    writer = csv.DictWriter(file, fieldnames=header)
    writer.writeheader()
    writer.writerows(global_sales)



