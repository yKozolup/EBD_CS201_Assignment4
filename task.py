import csv
import json
import pandas as pd
import matplotlib.pyplot as plt

with open("global_sales.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    data_gs = list(reader)

with open("regional_tariffs.json", "r", encoding="utf-8") as file:
    data_rf = json.load(file)

for row in data_gs:
    if row["revenue"] == "N/A":
        row["revenue"] = 0
    else:
        row["revenue"] = float(row["revenue"])
    if row["quantity"] == "N/A":
        row["quantity"] = 0
    else:
        row["quantity"] = int(row["quantity"])
for key in data_rf:
    if data_rf[key] == "N/A":
        data_rf[key] = 0
    else:
        data_rf[key] = float(data_rf[key])

for row in data_gs:
    tariff = data_rf[row["region"]]
    row["net_profit"] = row["revenue"] - (row["revenue"] * (tariff / 100))
    row["net_profit"] = round(row["net_profit"], 2)

with open("cleaned_sales_updated.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=data_gs[0].keys())
    writer.writeheader()
    writer.writerows(data_gs)

category_profit = {}
for row in data_gs:
    category = row["product_category"]
    profit = row["net_profit"]
    category_profit[category] = round(category_profit.get(category, 0) + profit, 2)
# print(category_profit)

average_profit = sum(category_profit.values()) / len(category_profit)
above_average = {
    category: profit for category, profit in category_profit.items() if profit > average_profit
}
# print(above_average)

sorted_categories = sorted(above_average.items(), key=lambda item: item[1],
                           reverse=True
)
# print(sorted_categories)

with open("top_categories.json", "w", encoding="utf-8") as file:
    json.dump(sorted_categories, file, indent=4)

df = pd.DataFrame(
    sorted_categories,
    columns=["Product Category", "Net Profit"]
)

# print(df)

colors = ["#FF1493", "#FF69B4", "#FFB6C1", "pink"]
plt.figure(figsize=(12, 8))
plt.bar(df["Product Category"], df["Net Profit"], color = colors)
plt.title("Net Profit of Top Product Categories")
plt.xlabel("Product Category")
plt.ylabel("Net Profit")

plt.show()