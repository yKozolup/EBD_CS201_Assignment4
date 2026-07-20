import csv
import json
import pandas as pd
import matplotlib.pyplot as plt

#Створили список словників
with open("global_sales.csv", "r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    sales = list(reader)

cleaned_data = []
for row in sales:
    if row["quantity"] == "N/A":
        row["quantity"] = 0
    if row["revenue"] == "N/A":
        row["revenue"] = 0
    row["quantity"] = int(float(row["quantity"]))
    row["revenue"] = int(float(row["revenue"]))

    cleaned_data.append(row)

#Створили словник
with open("regional_tariffs.json","r", encoding="utf-8") as file:
    tariffs = json.load(file)

cleaned_tariffs = {}
for region, value in tariffs.items():
    if value == "N/A":
        cleaned_tariffs[region] = 0
    else:
        cleaned_tariffs[region] = int(float(value))

#Колонка з Net Profit
for row in cleaned_data:
    row["net profit"]= int(row["revenue"] - (row["revenue"] * (cleaned_tariffs[row["region"]] / 100)))

#Створили файл
with open("cleaned_sales_updated.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=cleaned_data[0].keys())
    writer.writeheader()
    writer.writerows(cleaned_data)

# print(cleaned_data)
# print(cleaned_tariffs)

#Порожній словник
profit_category = {}
for row in cleaned_data:
    if row["product_category"] in profit_category:
        profit_category[row["product_category"]] += row["net profit"]
    else :
        profit_category[row["product_category"]] = row["net profit"]
print(f"Прибуток за категоріями: {profit_category}")

#Середній прибуток
average_profit = sum(profit_category.values()) / len(profit_category)
print(f"Середній прибуток: {average_profit:.2f}")

#Відсортовані категорії
higher_average = {}
for category, profit in profit_category.items():
    if profit > average_profit:
        higher_average[category] = profit
sorted_categories = sorted(higher_average.items(), key=lambda item: item[1], reverse=True)

print(sorted_categories)

#Створюємо новий json файл
with open ("top_categories.json", "w", encoding="utf-8" ) as file:
    json.dump(sorted_categories, file, indent=4, ensure_ascii=False)

#Створення таблиці
df = pd.DataFrame(sorted_categories, columns=["category", "profit"])
print(df)

#Побудова графіка
plt.figure()
plt.bar(df["category"], df["profit"] / 1000000,  color="violet", width=0.6)
plt.ylim(8,9)
plt.title("Прибуток топ-категорій")
plt.xlabel("Категорія")
plt.ylabel("Прибуток (млн)")
plt.show()