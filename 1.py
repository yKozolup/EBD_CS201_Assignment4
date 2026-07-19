import csv
import json
import pandas as pd
with open("global_sales.csv","r",encoding="utf-8") as file:
    reader=csv.DictReader(file)
    sales=list(reader)
with open("regional_tariffs.json","r",encoding="utf-8") as file:
    regional_tariffs=json.load(file)
for sale in sales:
    if sale["quantity"]=="N/A":
        sale["quantity"]=0
    sale["quantity"]=float(sale["quantity"])
    if sale["revenue"]=="N/A":
        sale["revenue"]=0
    sale["revenue"] =float(sale["revenue"])
for tariff in regional_tariffs:
    if regional_tariffs[tariff]=="N/A":
        regional_tariffs[tariff]=0
    regional_tariffs[tariff]=float(regional_tariffs[tariff])
for sale in sales:
    for tariff in regional_tariffs:
        if sale["region"]==tariff:
            sale["net_profit"]=round((sale["revenue"])-((sale["revenue"])*(regional_tariffs[tariff]/100)),2)
with open("cleaned_sales_updated.csv","w",encoding="utf-8",newline="") as file:
    writer = csv.DictWriter(file, fieldnames=['transaction_id','date','region','product_category','quantity','revenue','net_profit'])
    writer.writeheader()  # Обов'язково записуємо заголовки колонок
    writer.writerows(sales)

profits={}
for sale in sales:
    if sale["product_category"] not in profits:
        profits[sale["product_category"]]=0
    profits[sale["product_category"]]+=sale["net_profit"]
    profits[sale["product_category"]]=round(profits[sale["product_category"]],2)
avg_profit=round(sum(profits.values())/len(profits),2)
print(avg_profit)
print(profits)
effective_categories=dict(filter(lambda profit:profit[1]>avg_profit, profits.items()))
print(effective_categories)
sorted_effective_categories=dict(sorted(effective_categories.items(),key=lambda profit:profit[1],reverse=True))
print(sorted_effective_categories)
with open("top_categories.json","w",encoding="utf-8") as file:
    json.dump(sorted_effective_categories,file,indent=4)
df=pd.DataFrame(sorted_effective_categories.items(),columns=['Category', 'Profit'])
print(df)
import matplotlib.pyplot as plt
plt.bar(df['Category'],df['Profit']/1000000)
plt.xlabel("Category")
plt.ylabel("Profit, mln")
plt.title("Profits of top categories")
plt.show()

