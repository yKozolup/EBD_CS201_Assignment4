import csv
import json
import pandas as pd
import matplotlib.pyplot as plt

sales = []
with open("global_sales.csv", "r", encoding="utf-8", newline="") as csvfile:
    reader = csv.DictReader(csvfile)
    for row in reader:
        sales.append(row)

with open("regional_tariffs.json", "r", encoding="utf-8") as json_file:
    tariffs = json.load(json_file)

for sale in sales:
    if sale["quantity"] == "N/A":
        sale["quantity"] = 0
    if sale["revenue"] == "N/A":
        sale["revenue"] = 0
    sale["quantity"] = float(sale["quantity"])
    sale["revenue"] = float(sale["revenue"])

for region in tariffs:
    if tariffs[region] == "N/A":
        tariffs[region] = 0
    tariffs[region] = float(tariffs[region])

for sale in sales:
    sale["net_profit"] = round(sale["revenue"] - (sale["revenue"] * (tariffs[sale["region"]]/100)),2)

with open("cleaned_sales_updated.csv", "w", encoding="utf-8", newline="") as csvfile:
    writer = csv.DictWriter(csvfile, fieldnames=sales[0].keys())
    writer.writeheader()
    writer.writerows(sales)


new_sales = []
profit_per_category = {}
with open("cleaned_sales_updated.csv", "r", encoding="utf-8", newline="") as csvfile:
    reader = csv.DictReader(csvfile)
    for row in reader:
        new_sales.append(row)

for sale in new_sales:
    category = sale["product_category"]
    if category not in profit_per_category:
        profit_per_category[category] = 0
    profit_per_category[category] += float(sale["net_profit"])
average_profit = sum(profit_per_category.values()) / len(profit_per_category)
top_categories = {
    category: profit for category, profit in profit_per_category.items() if profit > average_profit
}
sorted_categories = dict(sorted(top_categories.items(), key=lambda x: x[1], reverse=True))
with open("top_categories.json","w", encoding="utf-8") as file:
    json.dump(sorted_categories, file, indent=4)

df = pd.DataFrame(sorted_categories.items(),columns=["category", "net_profit"])
print(df)
df.plot(x="category", y="net_profit", kind="bar")
plt.title("Top Categories Net Profit")
plt.xlabel("Category")
plt.ylabel("Profit")
plt.xticks(rotation=0)
plt.show()


