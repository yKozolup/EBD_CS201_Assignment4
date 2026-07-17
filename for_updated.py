import csv
import json


with open("global_sales_updated.csv", "r", encoding="utf-8") as file:
    global_sales_updated = list((csv.DictReader(file)))

total_category_profit = {}
for tran in global_sales_updated:
    if tran["product_category"] not in total_category_profit:
        total_category_profit[tran["product_category"]] = 0
    for category, amount in total_category_profit.items():
        if tran["product_category"] == category:
            total_category_profit[tran["product_category"]] += float(tran["net_profit"])


print(total_category_profit)