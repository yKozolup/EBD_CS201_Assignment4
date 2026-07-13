import csv
import json
#2
with open("global_sales.csv", "r", encoding = "utf-8", newline = "") as file:
    reader = csv.DictReader(file)
    data = list(reader)

with open("regional_tariffs.json", "r", encoding = "utf-8", newline = "") as file:
    tariffs = json.load(file)


#3
for row in data:
    if row["quantity"] == "N/A":
        row["quantity"] = 0
    else:
        row["quantity"] = float(row["quantity"])
    if row["revenue"] == "N/A":
        row["revenue"] = 0
    else:
        row["revenue"] = float(row["revenue"])


for key, value in tariffs.items():
    if value == "N/A":
        tariffs[key] = 0
    else:
        tariffs[key] = float(value)

#4
for row in data:
    region = row["region"]
    tariff = tariffs[region]
    revenue = row["revenue"]
    net_profit = round(revenue - (revenue * (tariff / 100)), 2)
    row["net_profit"] = net_profit

#5
with open("cleanes_sales_updated.csv", "w", encoding = "utf-8", newline = "") as file:
    writer = csv.DictWriter(file, fieldnames = ["transaction_id" , "date", "region" , "product_category" ,"quantity" ,"revenue", "net_profit"])
    writer.writeheader()
    writer.writerows(data)

#6
category_profit = {}
for row in data:
    category = row["product_category"]
    net_profit = row["net_profit"]
    if category not in category_profit:
        category_profit[category] = net_profit
    else:
        category_profit[category] += net_profit
for category in category_profit:
    category_profit[category] = round(category_profit[category], 2)

#7
avg_filtered_profit = {}
avg_profit = sum(category_profit.values()) / len(category_profit)
for category in category_profit:
    profit = category_profit[category]
    if profit > avg_profit:
        avg_filtered_profit[category] = profit

#8
sorted_profit = sorted(avg_filtered_profit, key = avg_filtered_profit.get, reverse = True)
sorted_profit_dict = {}
for category in sorted_profit:
    sorted_profit_dict[category] = category_profit[category]

#9
with open("top_categories.json", "w", encoding = "utf-8", newline = "") as file:
    json.dump(sorted_profit_dict, file, indent = 4)

#10
import pandas as pd
dataframe = pd.DataFrame.from_dict(sorted_profit_dict, orient = "index", columns = ["profit"])
print(dataframe)

#11
import matplotlib.pyplot as plt
plt.bar(sorted_profit_dict.keys(), sorted_profit_dict.values(), color = "turquoise", width = 0.8)
plt.title("Top Profits by Category")
plt.xlabel("Category")
plt.ylabel("Profit")
plt.grid(True)
plt.show()







