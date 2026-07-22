import csv
import json
with open("global_sales_updated.csv","r",encoding="utf-8") as file:
    global_sales_updated = list(csv.DictReader(file))
total_profit_in_category={}
for transaction in global_sales_updated:
    total_profit_in_category[transaction["product_category"]] = total_profit_in_category.get(transaction["product_category"], 0) + float(transaction["net_profit"])
avg=sum(total_profit_in_category.values())/len(total_profit_in_category)
above_avg={
category: profit
for category, profit in total_profit_in_category.items()
    if profit > avg
}
top_categories = dict(sorted(above_avg.items(), key=lambda item: item[1], reverse=True))

with open("top_categories.json", "w", encoding="utf-8") as file:
    json.dump(top_categories, file, ensure_ascii=False, indent=2)
