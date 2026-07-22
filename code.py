import json
import csv
import pandas as pd
with open("regional_tariffs.json", "r", encoding="utf-8") as file:
    tariffs = json.load(file)
with open("global_sales.csv", "r", encoding="utf-8") as file:
    sales = list(csv.DictReader(file))
for s in sales:
    if s["quantity"] == "N/A":
        s["quantity"] = 0
    else:
        s["quantity"] = int(s["quantity"])
    if s["revenue"] == "N/A":
        s["revenue"] = 0
    else:
        s["revenue"] = float(s["revenue"])
for t in tariffs:
    if tariffs[t] == "N/A":
        tariffs[t] = 0
    else:
        tariffs[t] = float(tariffs[t])
for s in sales:
    region = s["region"]
    tariff = tariffs[region]
    s["net_profit"] = s["revenue"] - (s["revenue"] *(tariff/100))
columns = ["transaction_id","date","region","product_category","quantity","revenue", "net_profit"]
with open("cleaned_sales_updated.csv", "w", encoding="utf-8", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=columns)
    writer.writeheader()
    writer.writerows(sales)
newdict = {}
for s in sales:
    if s["product_category"] not in newdict:
        newdict[s["product_category"]] = 0
    newdict[s["product_category"]] = newdict[s["product_category"]] + s["net_profit"]
avgpr = sum(newdict.values())/len(newdict)
filteredcategories = filter(lambda c: newdict[c] > avgpr, newdict)
sortedcategories = sorted(filteredcategories, key=lambda c: newdict[c], reverse=True)
sortedcategories = {c: newdict[c] for c in sortedcategories}
with open("top_categories.json", "w", encoding="utf-8") as file:
    json.dump(sortedcategories, file, indent=4)
df = pd.DataFrame(sortedcategories.items(), columns=["category","net_profit"])
print(df)



