import csv
import json
with open("global_sales.csv","r",encoding="utf-8") as file:
    reader=csv.DictReader(file)
    sales=list(reader)
with open("regional_tariffs.json","r",encoding="utf-8") as file:
    regional_tariffs=json.load(file)
for sale in sales:
    if sale["quantity"]=="N/A":
        sale["quantity"]=0
    if sale["revenue"]=="N/A":
        sale["revenue"]=0
for tariff in regional_tariffs:
    if regional_tariffs[tariff]=="N/A":
        regional_tariffs[tariff]=0
for sale in sales:
    for tariff in regional_tariffs:
        if sale["region"]==tariff:
            sale["net_profit"]=round(float(sale["revenue"])-(float(sale["revenue"])*(float(regional_tariffs[tariff])/100)),2)


print(sales)
print(regional_tariffs)