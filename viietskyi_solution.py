import csv
import json
import pandas as pd
import matplotlib.pyplot as plt

#2-3
local_sales = []
with open("global_sales.csv", "r", encoding="utf-8") as file: #Відкриваємо файл по рідеру
    reader = csv.DictReader(file)
    for row in reader: #Додаємо все у словник
        local_sales.append(row)

    for row in local_sales: #Шукаємо N/A
        if row["quantity"] == "N/A":
            row["quantity"] = 0
        if row["revenue"] == "N/A":
            row["revenue"] = 0
        row["quantity"] = int(row["quantity"])
        row["revenue"] = float(row["revenue"])

with open("regional_tariffs.json", "r", encoding="utf-8") as file:
    tariffs = json.load(file) #Додаємо у словник
    for region in tariffs:
        if tariffs[region] == "N/A": #Шукаємо N/A
            tariffs[region] = 0
        tariffs[region] = float(tariffs[region])

#4
for row in local_sales:
    tariff = tariffs[row["region"]]  #Регіон з джейсон
    row["net_profit"] = row["revenue"] - (row["revenue"] * (tariff / 100))

#5
columns = ["transaction_id", "date", "region", "product_category", "quantity", "revenue", "net_profit"]
with open("cleaned_sales_updated.csv", "w", encoding="utf-8", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=columns)
    writer.writeheader()  #Заголовки колонок
    writer.writerows(local_sales)  #Всі рядки даних

#6
category_profit = {}
for row in local_sales:
    category = row["product_category"]
    if category not in category_profit: #Перевіряємо чи є в словнику
        category_profit[category] = 0 #Зустрічаємо перший раз категорію
    category_profit[category] += row["net_profit"]

#7
average_profit = sum(category_profit.values()) / len(category_profit)

top_categories = dict(
    filter(lambda item: item[1] > average_profit, category_profit.items())
)

#8
def get_profit(item): #Беремо профіт
    return item[1]

sorted_pairs = sorted(top_categories.items(), key=get_profit, reverse=True) #Сортуємо
sorted_categories = dict(sorted_pairs)

#9
with open("top_categories.json", "w", encoding="utf-8") as file:
    json.dump(sorted_categories, file, indent=4)

#10
df = pd.DataFrame(sorted_pairs, columns=["product_category", "net_profit"])
print(df)

#11
categories = [pair[0] for pair in sorted_pairs]
profits = [pair[1] for pair in sorted_pairs]
bars = plt.bar(categories, profits)

plt.title("Топ-категорії за прибутком", fontsize=14)
plt.xlabel("Категорія товарів")
plt.ylabel("Чистий прибуток, млн $")
plt.bar_label(bars, labels=[f"{p/1000000:.2f}M" for p in profits])
plt.show()
