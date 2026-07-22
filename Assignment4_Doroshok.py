import csv
import json
import pandas as pd
import matplotlib.pyplot as plt
#2
sales_data = []
with open("global_sales.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    for row in reader:
        sales_data.append(row)
with open("regional_tariffs.json", "r", encoding="utf-8") as file:
    regions_data = json.load(file)
#3
for row in sales_data:
    if row["quantity"] == "N/A":
        row["quantity"] = 0
    else:
        row["quantity"] = float(row["quantity"])
for row in sales_data:
    if row["revenue"] == "N/A":
        row["revenue"] = 0
    else:
        row["revenue"] = float(row["revenue"])
for region in regions_data:
    if regions_data[region] == "N/A":
        regions_data[region] = 0
    else:
        regions_data[region] = int(regions_data[region])
#4
for region in sales_data:
    tariff = regions_data[region["region"]]
    revenue = region["revenue"]
    net_profit = revenue - (revenue * (tariff / 100))
    region["net_profit"] = net_profit
#5
with open("cleaned_sales_updated.csv", "w", encoding="utf-8", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=sales_data[0].keys())
    writer.writeheader()
    writer.writerows(sales_data)
#6
product_category_profit = {}
for row in sales_data:
    category = row["product_category"]
    profit = row["net_profit"]
    if category in product_category_profit:
        product_category_profit[category] += profit
    else:
        product_category_profit[category] = profit
#7
average_profit = sum(product_category_profit.values()) / len(product_category_profit)
top_categories = {category: profit for category, profit in product_category_profit.items() if profit > average_profit}
#8
sorted_top_categories = sorted(top_categories.items(), key=lambda item: item[1], reverse=True)
#9
with open("top_categories.json", "w", encoding="utf-8") as file:
    json.dump(sorted_top_categories, file, indent=4)
#10
df_top_categories = pd.DataFrame(sorted_top_categories)
#11
categories = [item[0] for item in sorted_top_categories]
profits = [item[1] for item in sorted_top_categories]
plt.figure(figsize=(9, 6))
plt.bar(categories, profits, color=["#ff3399", "#ff66cc", "#ff99ff","#ffccff"])
plt.title("Стовпчикова діаграма прибутку топ категорій")
plt.xlabel("Категорія")
plt.ylabel("Прибуток")
plt.show()

