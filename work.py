import pandas as pd
import matplotlib.pyplot as plt
import csv
import json

with open("global_sales.csv", "r", encoding="utf-8") as csvfile:
    list_of_dictionaries = list(csv.DictReader(csvfile))
    print(list_of_dictionaries)

with open("regional_tariffs.json", "r", encoding="utf-8") as jsonfile:
    regional_tariffs = json.load(jsonfile)

for key, tariff in regional_tariffs.items():
    if tariff == "N/A":
        regional_tariffs[key] = 0
    else:
        regional_tariffs[key] = float(regional_tariffs[key])

for sale in list_of_dictionaries:
    if sale["revenue"] == "N/A":
        sale["revenue"] = 0
    else:
        sale["revenue"] = float(sale["revenue"])

    if sale["quantity"] == "N/A":
        sale["quantity"] = 0
    else:
        sale["quantity"] = float(sale["quantity"])

    i = int(regional_tariffs[sale["region"]])
    net_profit = sale["revenue"] - (sale["revenue"] * (i / 100))
    sale["net_profit"] = net_profit

for region, tariff in regional_tariffs.items():
    if tariff == "N/A":
        regional_tariffs[region] = 0
    else:
        regional_tariffs[region] = float(tariff)

with open("cleaned_sales_updated.csv", "w", encoding="utf-8",newline="") as file:
    writer = csv.DictWriter(file, list_of_dictionaries[0].keys())
    writer.writeheader()
    writer.writerows(list_of_dictionaries)

sum_net_profit = {}
for sale in list_of_dictionaries:
    cat_name = sale["product_category"]
    if cat_name not in sum_net_profit:
        sum_net_profit[cat_name] = 0
    sum_net_profit[cat_name] += sale["net_profit"]

avg_profit = sum(sum_net_profit.values()) / len(sum_net_profit)
forsaken_profit = [i for i, u in sum_net_profit.items() if u > avg_profit]

forsaken_profit1 = [(i, u) for i, u in sum_net_profit.items() if u > avg_profit]
forsaken_profit1 = sorted(forsaken_profit1, key=lambda x: x[1], reverse=True)

top_categories = dict(forsaken_profit1)
with open("top_categories.json", "w", encoding="utf-8") as file:
    json.dump(top_categories, file, ensure_ascii=False, indent=4)

top_categories = pd.DataFrame(list(top_categories.items()), columns=["Category", "Net profit"])

plt.figure(figsize=(10, 6))
plt.bar(top_categories["Category"], top_categories["Net profit"])
plt.title("Top categories", fontsize=14)
plt.xlabel("Category", fontsize=12)
plt.ylabel("Net profit (in mln)", fontsize=12)
plt.show()





