import json
import csv
import matplotlib.pyplot as plt
import pandas as pd

def clean_data(value):
    if value == "N/A":
        return 0.0
    else:
        return float(value)

sales = []
with open("global_sales.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    for row in reader:
        sales.append(row)


with open("regional_tariffs.json", "r", encoding="utf-8") as file:
    tariffs = json.load(file)

for row in sales:
    row["quantity"] = clean_data(row["quantity"])
    row["revenue"] = clean_data(row["revenue"])

for region, tariff in tariffs.items():
    tariffs[region] = clean_data(tariff)


for row in sales:
    region = row["region"]
    revenue = row["revenue"]
    tariff = tariffs.get(region, 0.0)

    net_profit = revenue - (revenue * tariff/100)
    row["net_profit"] = net_profit

with open("cleaned_sales_updated.csv", "w", encoding="utf-8", newline="") as file:
    fieldnames = sales[0].keys()
    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(sales)

category_profits = {}
for row in sales:
    categ = row["product_category"]
    prof = row["net_profit"]
    category_profits[categ] = category_profits.get(categ, 0) + prof

avg_profit = sum(category_profits.values()) / len(category_profits)

filtered_categories = {categ:profit for categ,profit in category_profits.items() if profit > avg_profit}

sorted_top_categories = {
    cat: filtered_categories[cat]
    for cat in sorted(filtered_categories, key=filtered_categories.get, reverse=True)
}

with open("top_categories.json", "w", encoding="utf-8") as file:
    json.dump(sorted_top_categories, file, indent=4)

df_top = pd.DataFrame(list(sorted_top_categories.items()), columns=["category", "Net Profit"])
print(df_top)
plt.figure(figsize=(10, 6))
plt.bar(df_top["category"], df_top["Net Profit"], color="blue")
plt.title("Top Categories", fontsize=16)
plt.xlabel("Category", fontsize=14)
plt.ylabel("Net Profit($)", fontsize=14)
plt.show()