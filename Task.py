import csv
import json
import pandas as pd
import matplotlib.pyplot as plt
from unicodedata import category

sales_data = []
with open("global_sales.csv", "r", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        sales_data.append(row)
with open("regional_tariffs.json", "r", encoding="utf-8") as f:
    regional_tariffs = json.load(f)
for region, tariff in list(regional_tariffs.items()):
    if tariff == "N/A" or tariff is None:
       regional_tariffs[tariff] = 0.0
    else:
        regional_tariffs[region] = float(tariff)
    for row in sales_data:
        if row["quantity"] == "N/A" or row["quantity"] is None:
            row["quantity"] = 0.0
        else:
            row["quantity"] = int(row["quantity"])
        if row["revenue"] == "N/A" or row["revenue"] is None:
            row["revenue"] = 0.0
        else:
            row["revenue"] = float(row["revenue"])
for row in sales_data:
    current_region = row["region"]
    raw_tariff = regional_tariffs.get(current_region, 0.0)
    if raw_tariff == "N/A" or raw_tariff is None:
        tariff = 0.0
    else:
        tariff = float(raw_tariff)
    revenue = row["revenue"]
    net_profit = revenue - (revenue * (tariff/100))
    row["net_profit"] = round(net_profit, 2)
names = list(sales_data[0].keys())
with open("cleaned_sales_updated.csv", "w", newline="",  encoding="utf-8") as f:
    writer = csv.DictWriter(f, names)
    writer.writeheader()
    writer.writerows(sales_data)
category_profit = {}
for row in sales_data:
    category = row["product_category"]
    profit = row["net_profit"]
    if category in category_profit:
        category_profit[category] += profit
    else:
        category_profit[category] = profit
total_sum = sum(category_profit.values())
average_profit = total_sum / len(category_profit)
top_category = {
    category: profit
    for category, profit in category_profit.items()
    if profit > average_profit
}
sorted_tuples = sorted(top_category.items(), key=lambda x: x[1], reverse=True)
sorted_top_categories = dict(sorted_tuples)
with open("top_categories.json", "w", encoding="utf-8") as f:
    json.dump(sorted_top_categories, f, ensure_ascii=False, indent=4)
df = pd.DataFrame(list(sorted_top_categories.items()), columns=["Категорія", "Чистий прибуток"])
print(df.to_string(index=False))
print(f"\nСередній прибуток по всіх категоріях: {average_profit:.2f}\n")
categories = list(sorted_top_categories.keys())
profits = list(sorted_top_categories.values())
plt.figure(figsize=(20, 10))
plt.bar(categories, profits, color="green", edgecolor="black")
plt.title("Топ категорій товарів за чистим прибутком")
plt.xlabel("Категорії товару")
plt.ylabel("Чистий прибуток($)")
plt.tight_layout()
plt.show()