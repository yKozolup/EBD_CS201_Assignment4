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

avg = sum(total_category_profit.values()) / len(total_category_profit)
above_avg = {category: round(profit, 2) for category, profit in total_category_profit.items() if profit > avg}

top_categories = dict(sorted(above_avg.items(), key=lambda item: item[1], reverse=True))

with open("top_categories.json", "w", encoding="utf-8") as file:
    json.dump(top_categories, file, ensure_ascii=False, indent=4)