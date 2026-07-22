import csv
import json
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
global_sales=[]
regional_tarrifs={}
#read csv and insert it into list of dicts#
with open("global_sales.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    for row in reader:
        global_sales.append(row)
#read json and insert it into dict#
with open("regional_tariffs.json", "r", encoding="utf-8") as file:
    regional_tarrifs = json.load(file)
#change all "N/A" in global sales into 0#
for i in global_sales:
    if i["quantity"]=="N/A":
        i["quantity"]=0
    if i["revenue"]=="N/A":
        i["revenue"]=0
    i["quantity"]=int(i["quantity"])
    i["revenue"]=float(i["revenue"])
#change all "N/A" in regional tarrifs into 0#
for i in regional_tarrifs:
    if regional_tarrifs[i]=="N/A":
        regional_tarrifs[i]=0
    regional_tarrifs[i]=float(regional_tarrifs[i])
#calculate net profit for all sales#
for i in global_sales:
    for j in regional_tarrifs:
        if i["region"]==j:
            i["net_profit"]=i["revenue"]-(i["revenue"]*(regional_tarrifs[j]/100))
#create new csv file with cleaned data#
with open("cleaned_sales_updated.csv", "w", encoding="utf-8", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=["transaction_id", "date", "region", "product_category", "quantity", "revenue", "net_profit"])
    writer.writeheader()
    writer.writerows(global_sales)

#create and fill summed net profit by categories#
category_profit={}
for i in global_sales:
    if i["product_category"] not in category_profit:
        category_profit[i["product_category"]] = i["net_profit"]
    else:
        category_profit[i["product_category"]] += i["net_profit"]

#average profit and  only these categories that has higher income than average#
profit=0
for i in category_profit:
    profit+=category_profit[i]
avg_profit=profit/len(category_profit)
top_categories = list(filter(lambda x: x[1] > avg_profit, category_profit.items()))

#sort categories by their avg profit#
top_categories.sort(key=lambda x: x[1], reverse=True)
top_categories=dict(top_categories)

#write top categories into csv file#
with open("top_categories.json", "w", encoding="utf-8") as file:
    json.dump(top_categories, file, indent=4)

#pandas view#
df = pd.DataFrame(list(top_categories.items()), columns=["product_category", "net_profit"])
print(df)

#create variables for graph#
categories = list(top_categories.keys())
profits = list(top_categories.values())

#create graph#
plt.figure(figsize=(10, 6))
plt.bar(categories, profits, color="steelblue")

plt.title("Топ категорії товарів за чистим прибутком")
plt.xlabel("Категорія товару")
plt.ylabel("Чистий прибуток у мільйонах")
plt.show()