import csv
import json
# пункт 2
sales= []
with open("global_sales.csv", mode= "r", encoding="UTF-8") as csv_file:
    reader = csv.DictReader(csv_file)
    for row in reader:
        sales.append(row)

with open("regional_tariffs.json", mode= "r", encoding="UTF-8") as json_file:
    tariffs = json.load(json_file)
#пункт 3
cleaned_sales= []
for row in sales:
    quantity_raw=row["quantity"]
    quantity =int(quantity_raw) if quantity_raw !="N/A" else 0

    revenue_raw=row["revenue"]
    revenue= float(revenue_raw) if revenue_raw !="N/A" else 0

    cleaned_rows={
        "transaction_id":row["transaction_id"],
        "date":row["date"],
        "region":row["region"],
        "product_category":row["product_category"],
        "quantity":quantity,
        "revenue":revenue,
    }
    cleaned_sales.append(cleaned_rows)
#пункт 4
for row in cleaned_sales:
    region = row["region"]
    revenue = row["revenue"]
    raw_tariff = tariffs.get(region, 0)
    tariff = 0 if raw_tariff == "N/A" else float(raw_tariff)
    net_profit= revenue - (revenue*(tariff/100))
    row["net_profit"] = round(net_profit,2)
#пункт5
with open("cleaned_sales_updated.csv", mode= "w", encoding="utf-8") as csv_file:
    writer = csv.DictWriter(csv_file, fieldnames=[ "transaction_id", "date", "region", "product_category", "quantity", "revenue", "net_profit"
])
    writer.writeheader()
    writer.writerows(cleaned_sales)
#пункт 6
category_profit= {}
for row in cleaned_sales:
    category = row["product_category"]
    net_profit= row["net_profit"]
    if category in category_profit:
        category_profit[category] += net_profit
    else:
        category_profit[category]=net_profit
#пункт 7
every_profit = list(category_profit.values())
aver_profit=sum(every_profit)/len(every_profit) if len(every_profit)>0 else 0

prof_morethan_aver= [(categ, prof) for categ, prof in category_profit.items() if prof > aver_profit ]
#пункт 8 через сортед і лямбду
successf_categories= sorted(prof_morethan_aver, key=lambda item: item[1], reverse=True)
#пункт 9
with open("top_categories.json" , mode="w", encoding="utf-8") as json_file:
    json.dump(successf_categories, json_file)