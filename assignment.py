import csv
import json

with open("global_sales.csv", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    data_csv = [i for i in reader]

for row in data_csv:
    if row["quantity"]=="N/A":
        row["quantity"]=0
    else:
        row["quantity"]=int(row["quantity"])

    if row["revenue"]=="N/A":
        row["revenue"]=0.0
    else:
        row["revenue"]=float(row["revenue"])

with open("regional_tariffs.json",encoding="utf-8") as file:
    regional_tariffs=json.load(file)

for tariff in regional_tariffs:
    if regional_tariffs[tariff]=="N/A":
        regional_tariffs[tariff]=0.0
    else:
        regional_tariffs[tariff]=float(regional_tariffs[tariff])

for row in data_csv:
    region=row["region"]
    tariff=regional_tariffs[region]
    row["net_profit"]=row["revenue"]-(row["revenue"]*(tariff/100))

with open("cleaned_sales_updated.csv","w",encoding="utf-8", newline="") as file:
    writer=csv.DictWriter(file,fieldnames=["transaction_id","date","region","product_category","quantity","revenue","net_profit"])
    writer.writeheader()
    writer.writerows(data_csv)

category_profit = {}

for row in data_csv:
    if row["product_category"] in category_profit:
        category_profit[row["product_category"]] += row["net_profit"]
    else:
        category_profit[row["product_category"]] = row["net_profit"]


total=0
count=0

for category in category_profit:
    total+=category_profit[category]
    count+=1

avg_net=total/count

top_categories=dict(filter(lambda x: x[1]>avg_net,category_profit.items()))
top_categories_sorted=sorted(top_categories.items(), key=lambda x: x[1], reverse=True)

with open("top_categories.json","w", encoding="utf-8") as file:
    json.dump([{"category":a, "net_profit":b} for a,b in sorted(top_categories.items(), key=lambda x: x[1], reverse=True)],file, indent=4)

import pandas as pd
df = pd.DataFrame(list(top_categories_sorted), columns=["category","net_profit"])
df["net_profit"]=df["net_profit"].round(2)
df.index=df.index + 1
print(df)

import matplotlib.pyplot as plt

plt.figure(figsize=(6, 7))
plt.bar(df['category'], df['net_profit'], color='purple')

plt.title('Top categories', fontsize=14)
plt.xlabel('Product category', fontsize=14)
plt.ylabel('Net profit', fontsize=14)


plt.savefig('top_categories_chart.png', dpi=150)
plt.show()