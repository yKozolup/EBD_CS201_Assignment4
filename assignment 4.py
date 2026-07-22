import csv
import json
import pandas as pd
import matplotlib.pyplot as plt

with open("regional_tariffs.json", "r", encoding="utf-8") as file:
    regional_tariffs = json.load(file)
    for region in regional_tariffs:
        if regional_tariffs[region] == "N/A":
            regional_tariffs[region] = 0
        else:
            regional_tariffs[region]= float(regional_tariffs[region])
    print(regional_tariffs)

with open("global_sales.csv", "r", encoding="utf-8") as file:
    reader = list(csv.DictReader(file))
    for row in reader:
        if row["quantity"] == "N/A":
            row["quantity"] = 0
        else:
            row["quantity"] = int(row["quantity"])

        if row["revenue"] == "N/A":
            row["revenue"] = 0
        else:
            row["revenue"] = float(row["revenue"])

        row["net_profit"] = round(row["revenue"] - (row["revenue"] * (regional_tariffs[row["region"]] / 100)),2)

with open("cleaned_sales_updated.csv", "w", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=["transaction_id", "date", "region", "product_category", "quantity", "revenue", "net_profit"])
    writer.writeheader()
    writer.writerows(reader)

net_profit_category_sum = {}
for row in reader:
   if row["product_category"] not in net_profit_category_sum:
       net_profit_category_sum[row["product_category"]] = row["net_profit"]
   else:
       net_profit_category_sum[row["product_category"]] += row["net_profit"]
print(net_profit_category_sum)

average_profit = sum(list(net_profit_category_sum.values())) / len(list(net_profit_category_sum))
print(average_profit)
successful_categories = [(category, net_profit_sum) for category, net_profit_sum in net_profit_category_sum.items() if net_profit_sum > average_profit]
print(successful_categories)

sort_successful_categories = dict(sorted(successful_categories, key=lambda x: x[1], reverse=True))
print(sort_successful_categories)

with open("top_categories.json", "w", encoding="utf-8") as file:
    json.dump(sort_successful_categories, file, indent=1)

df = pd.DataFrame(sort_successful_categories.items(), columns=["category", "net_profit"])
print(df)

plt.figure(figsize=(10, 5))
plt.bar(df["category"], df["net_profit"], color="green")
plt.xlabel("Category")
plt.ylabel("Net Profit")
plt.title("Сумарний дохід кожної успішної категорії")
plt.show()




