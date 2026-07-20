# Імпортуємо необхідні бібліотеки
import csv
import json
import pandas as pd
import matplotlib.pyplot as plt

#2
global_sales = []
with open("global_sales.csv", "r", encoding="utf-8") as file:   # Зчитуємо CSV файл
    reader = csv.DictReader(file)
    for row in reader:
        global_sales.append(row)

with open("regional_tariffs.json", "r", encoding="utf-8") as file:   # Зчитуємо JSON файл
    tariffs = json.load(file)

#3
for row in global_sales:                          # Робимо цикл у try-except форматі для CSV
    try:
        row["quantity"] = int(row["quantity"])    # Переводимо в тип int
    except ValueError:                            # Шукаємо "N/A" та замінюєм на 0
        row["quantity"] = 0

    try:
        row["revenue"] = float(row["revenue"])     # Переводимо в тип float
    except ValueError:                             # Шукаємо "N/A" та замінюєм на 0
        row["revenue"] = 0.0


for region in tariffs:                              # Робимо цикл у try-except форматі для JSON
    try:
        tariffs[region] = float(tariffs[region])    # Переводимо в тип float
    except ValueError:                              # Шукаємо "N/A" та замінюєм на 0
        tariffs[region] = 0.0

#4
for row in global_sales:                                                       # Проходимся циклом по продажам
    tariff = tariffs[row["region"]]
    row["net_profit"] = round(row["revenue"] - (row["revenue"] * (tariff / 100)), 2)     # Додаємо у словник значення net_profit

#5
with open("cleaned_sales_updated.csv", "w", encoding="utf-8", newline="") as file:   # Записуємо новий CSV файл
    writer = csv.DictWriter(file, fieldnames=[
        "transaction_id",
        "date",
        "region",
        "product_category",
        "quantity",
        "revenue",
        "net_profit"])
    writer.writeheader()              # Заголовки колонок
    writer.writerows(global_sales)    # Рядки даних

#6
category_profit = {}
for row in global_sales:
    category = row["product_category"]
    if category not in category_profit:                                  # Перевіряємо чи є категорія в словнику
        category_profit[category] = 0
    category_profit[category] += row["net_profit"]                       # Розрахувуємо сумарний чистий прибуток для кожної категорії
for category in category_profit:
    category_profit[category] = round(category_profit[category], 2)

#7
average_profit = sum(category_profit.values()) / len(category_profit)                                   # Розраховуємо середній прибуток всіх категорій
best_categories = dict(filter(lambda x: x[1] > average_profit, category_profit.items()))   # Лишаємо ті, в яких прибуток більший за середній

#8
sorted_top_categories = dict(sorted(best_categories.items(), key=lambda x: x[1], reverse=True))    # Сортуємо успішні категорії за спаданям

#9
with open("top_categories.json", "w", encoding="utf-8") as file:        # Записуємо ще один новий файл, JSON
    json.dump(sorted_top_categories, file, indent=4)

#10
df = pd.DataFrame(list(sorted_top_categories.items()), columns=["product_category", "net_profit"])   # Створюємо завдяки Pandas таблицю
print(df)

#11
plt.figure(figsize=(12, 8))                                                          # Задаємо розмір фігури
categories = df["product_category"]
profits = df["net_profit"] / 1_000_000
colors = ["lightgreen", "lightblue", "darkred", "purple"]                            # Записуємо в яких кольорах будуть стовпці
bars = plt.bar(categories, profits, color=colors, edgecolor="black")
plt.title("Топ категорії за прибутком вище середнього", fontsize=14)            # Назва діаграми
plt.xlabel("Категорія товарів", fontsize=11)                                   # Деталі вісі X
plt.ylabel("Чистий прибуток, млн $", fontsize=11)                              # Деталі вісі Y
plt.bar_label(bars, labels=[f"${profit:.2f}M" for profit in profits], fontsize=10)    # Підписуємо стовпців
plt.show()                                                                            # Виводимо її