import csv
import json

# Очищення даних:
with open("global_sales.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    global_sales = list(reader)

for i in global_sales:
    if i["quantity"] == "N/A":
        i["quantity"] = 0
    else:
        i["quantity"] = int(i["quantity"])

    if i["revenue"] == "N/A":
        i["revenue"] = 0.0
    else:
        i["revenue"] = float(i["revenue"])

with open("regional_tariffs.json", "r", encoding="utf-8") as file:
    regional_tariffs = json.load(file)

for region, tariff in regional_tariffs.items():
    if tariff == "N/A":
        regional_tariffs[region] = 0.0
    else:
        regional_tariffs[region] = float(tariff)

# Оновлення даних:
for sale in global_sales:
    tariff = regional_tariffs.get(sale["region"], 0.0)
    net_profit = sale["revenue"] - (sale["revenue"] * (tariff / 100))
    sale["net_profit"] = net_profit

# Збереження оновленого масива у новий файл:
with open("cleaned_sales_updated.csv", "w", newline="", encoding="utf-8") as file:
    fieldnames = global_sales[0].keys()
    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(global_sales)

# Аналітика:
with open("cleaned_sales_updated.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    cleaned_sales = list(reader)

total_profit = {}
for sale in cleaned_sales:
    category = sale["product_category"]
    profit = float(sale["net_profit"])
    if category in total_profit:
        total_profit[category] += profit
    else:
        total_profit[category] = profit

# Середній та більший за середній прибутки:
average_profit = sum(total_profit.values()) / len(total_profit)
print(f"Середній прибуток за категорією – {average_profit:.2f}")

above_average = {
    category: profit
    for category, profit in total_profit.items()
    if profit > average_profit
}

# Cортування за спаданням прибутку, новий файл json:
above_average_sorted = dict(
    sorted(above_average.items(), key=lambda item: item[1], reverse=True)
)
print(f"Відсортовані успішні категорії", above_average_sorted)

with open("top_categories.json", "w", encoding="utf-8") as file:
    json.dump(above_average_sorted, file, indent=4, ensure_ascii=False)

# Візуалізація:
import pandas as pd
df = pd.DataFrame(
    list(above_average_sorted.items()),
    columns = ["product_category", "net_profit"]
)
print(df)

# Стовпчаста діаграма, яка відображає прибуток топ-категорій:
import matplotlib.pyplot as plt
plt.figure(figsize=(9, 5))
plt.bar(df["product_category"], df["net_profit"])
plt.title("Top categories by net profit")
plt.xlabel("Category")
plt.ylabel("Net profit")
plt.grid(axis="y", linestyle="--", alpha=0.3)
plt.show()
