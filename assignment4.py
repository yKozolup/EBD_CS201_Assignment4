import csv
import json
import pandas as pd
import matplotlib.pyplot as plt

#2 зчитання даних з csv та json за допомогою with open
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

#3 очищення даних від нечислових значень з використанням try, except ValueError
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

#4 розрахунок net profit за тарифами регіонів у regional_tariffs.json
for sale in sales:
    revenue = sale["revenue"]
    if sale["region"] in tariffs:
        tariff = tariffs[sale["region"]]
        sale["net_profit"] = revenue - (revenue * (tariff / 100))
        sale["net_profit"] = round(sale["net_profit"], 2)

#5 збереження оновлених транзакцій у cleaned_sales_updated.csv
with open("cleaned_sales_updated.csv", "w", encoding = "utf-8", newline = '') as file:
    writer = csv.DictWriter(file, fieldnames = sales[0].keys())
    writer.writeheader()
    writer.writerows(sales)

#6 створення нового словника, де ключами є категорія товару, а значеннями його сумарний чистий прибуток; проходячись по списку транзакцій
category_sales = {}

for sale in sales:
    if sale["product_category"] not in category_sales:
        category_sales[sale["product_category"]] = 0
    category_sales[sale["product_category"]] += sale["net_profit"]

for category in category_sales:
    category_sales[category] = round(category_sales[category], 2)

#7 розрахунок середнього чистого прибутку та фільтрація категорій, більших за нього, використовуючи функцію filter та lambda
suma = 0
for category in category_sales:
    suma += category_sales[category]
average_net_profit = suma / len(category_sales)
average_net_profit = round(average_net_profit, 2)

more_than_average_net_profit = dict(filter(lambda pr: pr[1] > average_net_profit, category_sales.items()))

#8 сортування категорія за спаданням прибудку за допомогою функції sorted
sorted_net_profit = dict(sorted(more_than_average_net_profit.items(), key = lambda pr: pr[1], reverse = True))

#9 збереження цих нових даних у top_categories.json з with open
with open("top_categories.json", "w", encoding = "utf-8") as file:
    json.dump(sorted_net_profit, file, indent = 4)

#10 виведення даних у вигляді таблиці, використовуючи Pandas DataFrame; додання назв колонок до них
df1 = pd.DataFrame(list(sorted_net_profit.items()), columns = ["Category", "Net profit"])
print(df1)

#11 побудова стовпчастої діаграми з Matplotlib із заголовком та підписаними осями
plt.figure(figsize = (7,6))
plt.bar(sorted_net_profit.keys(), sorted_net_profit.values(), color = "cornflowerblue")
plt.title("Чистий прибуток топ-категорій")
plt.xlabel("Категорії")
plt.ylabel("Чистий прибуток, млн")
plt.show()
