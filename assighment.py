import csv
import json
import pandas as pd
csv_data=[]
json_data={}
with open("global_sales.csv", "r") as file:
    csv_data=list(csv.DictReader(file))
with open("regional_tariffs.json", "r") as file:
    json_data=json.load(file)
for row in csv_data:
    if row["quantity"]=="N/A":
        row["quantity"]=0
    if row["revenue"]=="N/A":
        row["revenue"]=0
    row["revenue"]=float(row["revenue"])
    row["quantity"]=int(row["quantity"])
for row in json_data:
    if json_data[row]=="N/A":
        json_data[row]=0
    json_data[row] = float(json_data[row])
for row in csv_data:
    tariff=json_data[row["region"]]
    row["net_profit"]=row["revenue"]-(row["revenue"]*(tariff/100))
with open("new_files/cleaned_sales_updated.csv", "w", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=['transaction_id','date','region','product_category','quantity','revenue', 'net_profit'])
    writer.writeheader()
    writer.writerows(csv_data)
net_profits={}
for i in csv_data:
    if i["product_category"] in net_profits:
        continue
    else:
        net_profits[i["product_category"]]=0
for i in csv_data:
    for j in net_profits:
        if i["product_category"] == j:
            net_profits[j]+=i["net_profit"]
            net_profits[j]=round(net_profits[j],2)
average_profit=sum(net_profits.values())/len(net_profits)
net_profit_new={key: value for key, value in net_profits.items() if value>average_profit}
sorted_net_profits=dict(sorted(net_profit_new.items(), key=lambda x: x[1], reverse=True))
with open("new_files/top_categories.json", "w", newline="") as file:
    json.dump(sorted_net_profits, file, indent=4)
df = pd.DataFrame(sorted_net_profits.items(),columns=["product_category", "net_profit"])
print(df)
import matplotlib.pyplot as plt

plt.figure(figsize=(9, 6))

plt.bar(net_profit_new.keys(), net_profit_new.values())

plt.title("Top Product Categories by Net Profit")
plt.xlabel("Product Category")
plt.ylabel("Net Profit")

plt.xticks(rotation=45)
plt.grid(axis="y", linestyle="--", alpha=0.5)

plt.tight_layout()
plt.show()
