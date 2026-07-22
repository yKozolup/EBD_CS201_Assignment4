import csv
import json
import pandas as pd
import matplotlib.pyplot as plt

with open("global_sales.csv", "r", encoding="utf-8") as csvfile:
    csv_datalist = list(csv.DictReader(csvfile))

with open("regional_tariffs.json", "r", encoding="utf-8") as jsonfile:
    json_dict = json.load(jsonfile)

for sale in csv_datalist:
    if sale["quantity"] == "N/A":
        sale["quantity"] = 0
    if sale["revenue"] == "N/A":
        sale["revenue"] = 0
    sale["quantity"] = int(sale["quantity"])
    sale["revenue"] = float(sale["revenue"])


for region, tariff in json_dict.items():
    if tariff == "N/A":
        json_dict[region] = 0
    json_dict[region] = float(json_dict[region])

for sale in csv_datalist:
    region = sale["region"]
    tariff = json_dict[region]
    revenue = sale["revenue"]
    sale["net_profit"] = revenue - (revenue * (tariff/100))
    sale["net_profit"] = round(sale["net_profit"], 2)

with open("cleaned_sales_updated.csv", "w", encoding="utf-8", newline="") as f:
    columns = ["transaction_id", "date", "region", "product_category", "quantity", "revenue", "net_profit"]
    writer = csv.DictWriter(f, fieldnames=columns)
    writer.writeheader()
    writer.writerows(csv_datalist)

category_profit = {}
for sale in csv_datalist:
    category = sale["product_category"]
    if category not in category_profit:
        category_profit[category] = 0
    category_profit[category] += sale["net_profit"]

for category in category_profit:
    category_profit[category] = round(category_profit[category], 2)

print(category_profit)

average_profit = sum(category_profit.values()) / len(category_profit)
# print(average_profit)

categories_above_average = [category for category, profit in category_profit.items() if profit > average_profit]
# print(categories_above_average)

above_average_sorted = sorted(categories_above_average, key=lambda x: category_profit[x], reverse=True)
print(above_average_sorted)

top_categories = {category: category_profit[category] for category in above_average_sorted}
with open("top_categories.json", "w", encoding="utf-8") as f:
    json.dump(top_categories, f, indent=4)

top_table = pd.DataFrame(top_categories.items(), columns=["category", "net_profit"])
print(top_table)

plt.figure(figsize= (10,5))
a = plt.bar(top_categories.keys(), top_categories.values(), color="darkgreen")

plt.ylim(0, 10000000)
plt.title("ПОТУЖНІ категорії і їх Profit")
plt.xlabel("Category")
plt.ylabel("Net Profit")
plt.bar_label(a, fmt="%.2f")
plt.axhline(average_profit, color="red", label = "Average")
plt.legend()
plt.show()