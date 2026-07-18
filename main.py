import json
import csv
import pandas as pd
import matplotlib.pyplot as plt
#creating list of dictionaries of csv
with open("global_sales.csv","r",encoding="utf_8") as csvfile:
    reader = csv.DictReader(csvfile)
    sales = []
    for row in reader:
        sales.append(row)
#creating dictionary of json
with open("regional_tariffs.json", "r", encoding="utf-8") as jsonfile:
    regional_tariffs = json.load(jsonfile)
#cleaning data
for sale in sales:
    try:
        sale["quantity"] = int(sale["quantity"])
    except:
        sale["quantity"] = 0
    try:
        sale["revenue"]= float(sale["revenue"])
    except:
        sale["revenue"] = 0

# adding net_profit and creating new csv
for sale in sales:
    try:
        sale["net_profit"]=round(sale["revenue"]-(sale["revenue"]*(regional_tariffs[sale["region"]]/100)),2)
    except:
        sale["net_profit"]=sale["revenue"]
with open("cleaned_sales_updated.csv","w",encoding="utf_8", newline="") as file:
    writer = csv.DictWriter(file, sales[0].keys())
    writer.writeheader()
    writer.writerows(sales)

# creating dictionary of categories' net_profits
categories={}
for sale in sales:
    if sale["product_category"] not in categories:
        categories[sale["product_category"]]={}
        categories[sale["product_category"]]["net_profit"] = sale["net_profit"]
    else:
        categories[sale["product_category"]]["net_profit"]+=sale["net_profit"]
# calculating total and average profits
count=0
total=0
for category in categories.items():
    count+=1
    total+=category[1]["net_profit"]
average=total/count
# creating a list of dictionaries of above_average through list comprehension
above_average = [{"Category": category, "Net Profit": round(param["net_profit"],2)} for category, param in categories.items() if param["net_profit"] > average]
above_average_sorted=sorted(above_average,key=lambda x: x["Net Profit"],reverse=True)

# creating .json file of top categories
with open("top_categories.json","w",encoding="utf_8", newline="") as file:
    json.dump(above_average_sorted, file, indent=4)
# creating Pandas dataframe
df=pd.DataFrame(above_average_sorted,columns=["Category","Net Profit"])
print(df)

#creating bar chart using matplotlib
fig, ax = plt.subplots(figsize=(10, 6))
ax.bar(df['Category'], df['Net Profit'], color='yellow', edgecolor='navy')
ax.set_title('Top Categories by Net Profit (Above Average)', fontsize=16, fontweight='bold')
ax.set_xlabel('Product Category', fontsize=12)
ax.set_ylabel('Net Profit (in millions)', fontsize=12)
ax.grid(axis='y', linestyle='--', alpha=0.7)
plt.tight_layout()
plt.show()