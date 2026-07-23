import csv
import json
with open("global_sales.csv", "r") as sales_file:
    sales_data = list(csv.DictReader(sales_file))
with open("regional_tariffs.json", "r") as sales_file:
    tariffs = json.load(sales_file)
for sale in sales_data:
    if sale["quantity"] == "N/A":
        sale["quantity"] = 0
    else:
        sale["quantity"] = int(sale["quantity"])

    if sale["revenue"] == "N/A":
        sale["revenue"] = 0
    else:
        sale["revenue"] = float(sale["revenue"])

for region in tariffs:
    if tariffs[region] == "N/A":
        tariffs[region] = 0
    else:
        tariffs[region] = float(tariffs[region])
for sale in sales_data:
    tariff = tariffs[sale["region"]]
    sale["net_profit"] = sale["revenue"] - (sale["revenue"] * (tariff / 100))
with open("cleaned_sales_updated.csv", "w", newline="") as file:
    columns = list(sales_data[0].keys())
    writer = csv.DictWriter(file, fieldnames=columns)
    writer.writeheader()
    writer.writerows(sales_data)
category_profit = {}
for sale in sales_data:
    category = sale["product_category"]
    if category in category_profit:
        category_profit[category] += sale["net_profit"]
    else:
        category_profit[category] = sale["net_profit"]
category_profit.values()
suma = sum(category_profit.values())
lenth = len(category_profit)
average_profit = suma / lenth
top_categories = dict(
    filter(
        lambda x: x[1] > average_profit,
        category_profit.items()
    )
)
print(top_categories)
sorted_categories = dict(sorted(top_categories.items(), key=lambda x: x[1], reverse=True))
print(sorted_categories)
import json
with open("top_categories.json", "w") as file:
    json.dump(sorted_categories, file)
import pandas
df = pandas.DataFrame(list(sorted_categories.items()),columns=["Category", "Profit"])
print(df)
import matplotlib.pyplot as plt
categories = list(sorted_categories.keys())
profits = list(sorted_categories.values())
plt.bar(categories, profits)
plt.title("Profit by Category")
plt.xlabel("Category")
plt.ylabel("Profit")
plt.show()