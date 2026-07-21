import json
import csv
import pandas as pd
import matplotlib.pyplot as plt

sales_data=[]

with open("global_sales.csv","r",encoding="UTF-8") as f:
    csv_reader =csv.DictReader(f)
    for column in csv_reader:
        sales_data.append(column)

with open("regional_tariffs.json", 'r', encoding="UTF-8") as f:
    regional_tariffs =json.load(f)

for region, tariff in regional_tariffs.items():
    if tariff=="N/A":
        regional_tariffs[region]=0.0
    else:
        regional_tariffs[region]=float(tariff)
for column in sales_data:
    if column["quantity"]=="N/A":
        column["quantity"]=0
    else:
        column["quantity"]=int(column["quantity"])

    if column["revenue"]=="N/A":
        column["revenue"]=0.0
    else:
        column["revenue"]=float(column["revenue"])

for column in sales_data:
    region=column["region"]
    revenue=column["revenue"]
    tariff=regional_tariffs.get(region, 0.0)
    net_profit=revenue - (revenue * (tariff / 100))
    column["net_profit"]=round(net_profit,3)

column_names=list(sales_data[0].keys())
with open("clean_updated.csv", "w", encoding="UTF-8", newline="") as f:
    writer = csv.DictWriter(f, column_names)
    writer.writeheader()
    writer.writerows(sales_data)

product_category={}
for column in sales_data:
    profit=column["net_profit"]
    category=column["product_category"]
    if category in product_category:
        product_category[category]=product_category[category]+profit
    else:
        product_category[category]=profit
    for category in product_category:
        product_category[category]=round(product_category[category],3)



