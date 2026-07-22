import csv
import json
with open("global_sales_updated.csv","r",encoding="utf-8") as file:
    global_sales_updated = list(csv.DictReader(file))
total_profit_in_category={}
for transaction in global_sales_updated:
    total_profit_in_category[transaction["product_category"]] = total_profit_in_category.get(transaction["product_category"], 0) + float(transaction["net_profit"])
    