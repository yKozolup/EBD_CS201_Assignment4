import json
import csv
import pandas as pd
import matplotlib.pyplot as plt

with open("global_sales.csv", mode="r", encoding="UTF-8") as file:
    sales = list(csv.DictReader(file))

with open("regional_tariffs.json", mode="r", encoding="UTF-8") as jsonfile:
    tariffs = json.load(jsonfile)

for region, tariff in tariffs.items():
    if tariff == "N/A":
        tariffs[region] = 0.0
    else:
        tariffs[region] = float(tariff)

for column in sales:
    if column["quantity"] == "N/A":
        column["quantity"] = 0
    else:
        column["quantity"] = int(float(column["quantity"]))
    if column["revenue"] == "N/A":
        column["revenue"] = 0.0
    else:
        column["revenue"] = float(column["revenue"])

for row in sales:
    revenue = row["revenue"]
    region = row["region"]
    tariff = tariffs.get(region)
    row["net_profit"] = revenue - (revenue * (tariff / 100))

fieldnames = list(sales[0].keys())
with open("cleaned_sales_updated.csv", "w", encoding="utf-8", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(sales)

product_category_profit = {}
for row in sales:
    category = row["product_category"]
    profit = row["net_profit"]
    if category in product_category_profit:
        product_category_profit[category] += profit
    else:
        product_category_profit[category] = profit

average_profit = sum(product_category_profit.values()) / len(product_category_profit)
top_categories = dict(filter(lambda profitt: profitt[1] > average_profit, product_category_profit.items()))

top_categories = dict(sorted(top_categories.items(), key=lambda profitt: profitt[1], reverse=True))

with open("top_categories.json", "w", encoding="utf-8") as filejson:
    json.dump(top_categories, filejson, ensure_ascii=False, indent=4)

df = pd.DataFrame(list(top_categories.items()),columns=["Category", "Net Profit"])
print(df)

plt.bar(df["Category"], df["Net Profit"], color="pink")
plt.title("Top Categories", color="purple", fontsize=30, family="Arial", fontweight="bold")
plt.xlabel("Category", color="red", fontsize=20, family="Arial", fontweight="bold")
plt.ylabel("Net Profit", color="red", fontsize=20, family="Arial", fontweight="bold")
plt.show()
