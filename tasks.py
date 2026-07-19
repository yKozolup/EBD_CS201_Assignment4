import csv
import json
import pandas as pd
import matplotlib.pyplot as plt

#Зчитування даних CSV:
data = []
with open("global_sales.csv", "r", encoding="utf-8") as csvfile:
    reader = csv.DictReader(csvfile)
    for r in reader:
        data.append(r)

#Зчитування даних JSON:
with open("regional_tariffs.json", "r", encoding="utf-8") as jsonfile:
    regional_tariffs = json.load(jsonfile)


#Очищення файлу csv:
for d in data:
    if d["quantity"] == "N/A" or d["revenue"] == "N/A":
        d["revenue"] = 0.0
        d["quantity"] = 0.0
    else:
        d["quantity"] = float(d["quantity"])
        d["revenue"] = float(d["revenue"])

#Очищення файлу json:
for region, value in regional_tariffs.items():
    if value == "N/A":
        regional_tariffs[region] = 0.0
    else:
        regional_tariffs[region] = float(value)

#Розрахунок net profit для кожної транзакції
for d in data:
    tariff = regional_tariffs[d["region"]]
    net_profit = d["revenue"] - (d["revenue"]) * ( tariff / 100)
    d["net_profit"] = net_profit

#Збереження оновленого масиву транзакцій в новий файл
with open("cleaned_sales_updated.csv", "w", encoding="utf-8") as csvfile:
    writer = csv.DictWriter(csvfile, fieldnames=["transaction_id", "date", "region", "product_category",
                                                 "quantity", "revenue", "net_profit"])
    writer.writeheader()
    writer.writerows(data)

#Підрахунок сумарного чистого прибутку для кожної категорії:
category_net_profits = {}
for d in data:
    category = d["product_category"]
    profit = d["net_profit"]
    if category not in category_net_profits:
        category_net_profits[category] = 0.0
    category_net_profits[category] += profit
for category in category_net_profits:
    category_net_profits[category] = round(category_net_profits[category], 2)

#Розрахунок середнього прибутку серед всіх категорій та сортування категорій
average_profit = sum(category_net_profits.values()) / len(category_net_profits)
category_net_profits = {key: value for key, value in category_net_profits.items() if value > average_profit}

#Сортування за спаданням прибутку
category_net_profits = sorted(category_net_profits.items(), key=lambda x: x[1], reverse=True)

#Зберігання словника в новий файл json
with open("top_categories.json", "w", encoding="utf-8") as jsonfile:
    json.dump(category_net_profits, jsonfile, indent=4)

#Pandas DataFrame
df = pd.DataFrame(category_net_profits)
print(df)

#Bar chart
category = ["Furniture", "Food", "Toys", "Books"]
profits = [8590102.9, 8289225.59, 8074515.42, 7631445.48]
fig, ax = plt.subplots()
ax.bar(category, profits, align="center", color="pink")
ax.set_title("Найпопулярніші категорії", fontsize=24)
ax.set_xlabel("Категорії", fontsize=14)
ax.set_ylabel("Прибуток", fontsize=14)
plt.show()