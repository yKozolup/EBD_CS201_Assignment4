import pandas as pd
import numpy as np
import csv
import json
import matplotlib.pyplot as plt

with open("global_sales.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    global_sales = list(reader)
    for row in global_sales:
        if row["quantity"]=="N/A":
            row["quantity"]=0
        else:
            row["quantity"] = float(row["quantity"])
        if row["revenue"] == "N/A":
            row["revenue"]=0
        else:
            row["revenue"]=float(row["revenue"])



with open("regional_tariffs.json", "r", encoding="utf-8") as file:
    regional_tariffs = json.load(file)

    for region in regional_tariffs:
        if regional_tariffs[region] == "N/A":
            regional_tariffs[region] = 0.0
        else:
            regional_tariffs[region] = float(regional_tariffs[region])

    for row in global_sales:
        tariff = regional_tariffs.get(row["region"], 0)
        row["net_profit"] = round(row["revenue"] - (row["revenue"] * (tariff / 100)), 2)

with open("cleaned_sales_updated.csv", "w", encoding="utf-8", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=("transaction_id","date","region","product_category","quantity", "revenue","net_profit"))
    writer.writeheader()
    writer.writerows(global_sales)


with open("cleaned_sales_updated.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    cleaned_sales_updated = list(reader)
    category_profit = {}
    for row in cleaned_sales_updated:
        category = row["product_category"]
        if category not in category_profit:
            category_profit[category] =  0
        category_profit[category] += float(row["net_profit"])
        category_profit[category] = round(category_profit[category], 2)
print(category_profit)
total_profit = sum(category_profit.values())
average_profit = round(total_profit / len(category_profit), 2)
print(f"Average profit is {average_profit}")
filtered_category_profit = list(filter(lambda x: x[1]>average_profit, category_profit.items()))
print(filtered_category_profit)
sorted_filtered_category_profit = sorted(filtered_category_profit, key=lambda x: x[1], reverse=True)
print(sorted_filtered_category_profit)

with open("top_categories.json", "w", encoding="utf-8") as file:
    json.dump(dict(sorted_filtered_category_profit), file, indent=4)

df = pd.DataFrame(sorted_filtered_category_profit)
print("--- DataFrame ---")
print(df)

categories = [item[0] for item in sorted_filtered_category_profit]
profits = [item[1] for item in sorted_filtered_category_profit]

plt.bar(categories, profits, color="orange")
plt.title("Стовпчикова діаграма")
plt.show()
