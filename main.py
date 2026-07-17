import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import csv
import json
from csv import DictWriter

with open("global_sales.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    ql_sales = []
    for row in reader:
        ql_sales.append(row)
with  open("regional_tariffs.json", "r", encoding="utf-8") as file:
    regional_tariffs = json.load(file)
#прочитали файли та створили список словників і словник із витягнутими даними


for transaction in ql_sales:
    if transaction["quantity"] == "N/A":
        transaction["quantity"] = 0
    if transaction["revenue"] == "N/A":
        transaction["revenue"] = 0
    transaction["quantity"] = int(transaction["quantity"])
    transaction["revenue"] = float(transaction["revenue"])


for region, tariff in regional_tariffs.items():
    if tariff == "N/A":
        regional_tariffs[region] = 0
#замінили всюди некорткні дані на 0 та перетворили числа у float, int

for sale in ql_sales:
    sale["net_profit"] = sale["revenue"] - sale["revenue"] * regional_tariffs[sale["region"]]/100
#створили у кожному словнику зі списку новий ключ чистого прибутку та вирахували його за формулою

netpr_categories = {}
total = 0
for sale in ql_sales:
    if sale["product_category"] not in netpr_categories:
        netpr_categories[sale["product_category"]] = 0
    netpr_categories[sale["product_category"]] += sale["net_profit"]
    total += sale["net_profit"]
#у новому словнику додавали лише нові категорії та обраховували їхній загальний чистий прибуток

average = total / len(netpr_categories)
filtered_categories = {key: value for key, value in netpr_categories.items() if value > average}
top_categories = dict(sorted(filtered_categories.items(), key=lambda item: item[1], reverse=True))
pretty_top_categories = {key: round(value, 2) for key, value in top_categories.items()}
# відфільтрували словник за допомогою dict comprehension та відсотрували за спаданням прибутку, а потім заокруглили значення для гарного виведення

with open("top_categories.json", "w", encoding="utf-8") as file:
    json.dump(pretty_top_categories, file, indent=4)
#створили новий файл json, куди записали дані із нашими топ продажами

for sale in ql_sales:
    sale["net_profit"] = round(sale["net_profit"], 2)
with open("cleaned_sales_updated.csv", "w", encoding="utf-8", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=["transaction_id", "date", "region", "product_category", "quantity", "revenue", "net_profit"])
    writer.writeheader()
    writer.writerows(ql_sales)
#заокруглили чистий прибуток та завантажили повну таблицю у csv файл

data={
    "Categories": pretty_top_categories.keys(),
    "Net profit": pretty_top_categories.values()
}
df = pd.DataFrame(data)
print(df)
# за домогою бібліотеки вивели наші дані про топ категорії у вигляді таблиці

fig, ax = plt.subplots()
ax.bar(data['Categories'], data['Net profit'], color='pink')
ax.set_title('Net profit of top categories')
ax.set_xlabel("Categories")
ax.set_ylabel("Net profits in millions")
plt.show()
#створили стовпчасту діаграму з назвою, підписами осей