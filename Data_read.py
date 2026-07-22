import csv
import json
with open("global_sales.csv","r",encoding="utf-8") as file:
    global_sales = list(csv.DictReader(file))
with open("regional_tariffs.json","r",encoding="utf-8") as file:
    regional_tariffs = dict(json.load(file))
for transaction in global_sales:
    if transaction["quantity"]=="N/A":
        transaction["quantity"]=0
    if transaction["revenue"]=="N/A":
        transaction["revenue"]=0
    transaction["revenue"]=(float(transaction["revenue"]))
    transaction["quantity"]=float(transaction["quantity"])
for region in regional_tariffs:
    if regional_tariffs[region]=="N/A":
        regional_tariffs[region]=0
for transaction in global_sales:
    transaction["net_profit"] = transaction["revenue"] - (transaction["revenue"]*regional_tariffs[transaction["region"]]/100)
with open("global_sales_updated.csv", "w", encoding="utf-8", newline="") as file:
    columns = list(global_sales[0].keys())
    writer = csv.DictWriter(file, fieldnames=columns)
    writer.writeheader()
    writer.writerows(global_sales)
