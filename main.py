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
with open("cleaned_sales_updated.csv", "w", encoding="UTF-8", newline="") as f:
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
    product_category[category] = round(product_category[category], 3)


total_net_profit=sum(product_category[category] for category in product_category)
categories_amount=len(product_category)
average_profit=round(total_net_profit/categories_amount,3)

filtered_list=[(category, profit) for category, profit in product_category.items() if profit>average_profit]
filtered_list.sort(key=lambda x: x[1], reverse=True)
top_categories=dict(filtered_list)

with open ("top_categories.json", "w", encoding="UTF-8") as f:
    json.dump(top_categories, f, ensure_ascii=False, indent=4)

data_frame=pd.DataFrame(list(top_categories.items()),columns=['Product Category', 'Net Profit'])
print(data_frame)
print(f"Середній прибуток по категоріях: {round(average_profit,3)}")

categories_list=list(top_categories.keys())
profits_list=list(top_categories.values())
fig,ax=plt.subplots(figsize=(10,6))
ax.bar(categories_list,profits_list,label="Чистий прибуток")
ax.set_title("Чистий прибуток топ-категорій", fontsize=16,color="green")
ax.set_xlabel("Категорія", fontsize=12)
ax.set_ylabel("Чистий прибуток (в мільйонах доларів США)", fontsize=12)
ax.grid(True)
ax.legend(loc="upper right")
plt.show()
