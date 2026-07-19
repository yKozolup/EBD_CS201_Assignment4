import csv
import json
import pandas as pd
import matplotlib.pyplot as plt

sales = []
tariffs = {}

with open("global_sales.csv", "r", encoding = "utf-8") as file:
    reader = csv.DictReader(file)
    for row in reader:
        sales.append(row)

with open("regional_tariffs.json", "r", encoding = "utf-8") as file:
    reg_tariffs = json.load(file)
    for reg, tariff in reg_tariffs.items():
        tariffs[reg] = tariff

for sale in sales:
    try:
        sale["quantity"] = int(sale["quantity"])
    except ValueError:
        sale["quantity"] = 0
    try:
        sale["revenue"] = float(sale["revenue"])
    except ValueError:
        sale["revenue"] = 0

for region in tariffs:
    try:
        tariffs[region] = float(tariffs[region])
    except ValueError:
        tariffs[region] = 0

for sale in sales:
    revenue = sale["revenue"]
    if sale["region"] in tariffs:
        tariff = tariffs[sale["region"]]
        sale["net_profit"] = revenue - (revenue * (tariff / 100))
        sale["net_profit"] = round(sale["net_profit"], 2)

with open("cleaned_sales_updated.csv", "w", encoding = "utf-8", newline = '') as file:
    writer = csv.DictWriter(file, fieldnames = sales[0].keys())
    writer.writeheader()
    writer.writerows(sales)

category_sales = {}

for sale in sales:
    if sale["product_category"] not in category_sales:
        category_sales[sale["product_category"]] = 0
    category_sales[sale["product_category"]] += sale["net_profit"]

for category in category_sales:
    category_sales[category] = round(category_sales[category], 2)

suma = 0
for category in category_sales:
    suma += category_sales[category]
average_net_profit = suma / len(category_sales)
average_net_profit = round(average_net_profit, 2)

more_than_average_net_profit = dict(filter(lambda pr: pr[1] > average_net_profit, category_sales.items()))

sorted_net_profit = dict(sorted(more_than_average_net_profit.items(), key = lambda pr: pr[1], reverse = True))

with open("top_categories.json", "w", encoding = "utf-8") as file:
    json.dump(sorted_net_profit, file, indent = 4)


df1 = pd.DataFrame(list(sorted_net_profit.items()), columns = ["Category", "Net profit"])
print(df1)


plt.bar(sorted_net_profit.keys(), sorted_net_profit.values(), color = "cornflowerblue")
plt.title("Чистий прибуток топ-категорій")
plt.xlabel("Категорії")
plt.ylabel("Чистий прибуток, млн")
plt.show()
