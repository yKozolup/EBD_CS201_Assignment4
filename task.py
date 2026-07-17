import csv
import json
import pandas as pd
import matplotlib.pyplot as plt

with open("global_sales.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    list_of_dictionaries = list(reader)
    for transaction in list_of_dictionaries:
        if transaction["quantity"] == "N/A":
            transaction["quantity"] = 0
        else:
            transaction["quantity"] = int(transaction["quantity"])
        if transaction["revenue"] == "N/A":
            transaction["revenue"] = 0
        else:
            transaction["revenue"] = float(transaction["revenue"])
    #print(list_of_dictionaries)
with open("regional_tariffs.json", "r", encoding="utf-8") as file:
    writer = json.load(file)
    dictionary = dict(writer)
    for region in dictionary:
        if dictionary[region]=="N/A":
            dictionary[region]=0
        else:
            dictionary[region]=float(dictionary[region])
#print(dictionary)
for transaction in list_of_dictionaries:
    revenue = transaction["revenue"]
    tariff = dictionary[transaction["region"]]
    transaction["net_profit"] = round(revenue - (revenue * (tariff / 100)),2)
    #print(transaction)

with open("cleaned_sales_updated.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=["transaction_id", "date", "region", "product_category", "quantity", "revenue", "net_profit"])
    writer.writeheader()
    writer.writerows(list_of_dictionaries)

dict_category_profit = {}
categories = []
for transaction in list_of_dictionaries:
    if transaction["product_category"] not in categories:
        categories.append(transaction["product_category"])
#print(categories)

for category in categories:
    total_profit_cat = 0
    for transaction in list_of_dictionaries:
        if transaction["product_category"]==category:
            total_profit_cat += transaction["net_profit"]
            dict_category_profit[category] = round(total_profit_cat,2)
#print(dict_category_profit)

average_profit = round(sum(dict_category_profit.values()) / len(categories),2)
#print(average_profit)

clean_categories = filter(lambda item: item[1]>average_profit, dict_category_profit.items())
dict_clean_categories = dict(clean_categories)
#print(dict_clean_categories)
#for key, value in dict_category_profit.items():
    #if value > average_profit:
       # clean_categories[key] = value
#print(clean_categories)

profit_compared = dict(reversed(sorted(dict_clean_categories.items(), key = lambda item: item[1])))
#print(profit_compared)

with open("top_categories.json", "w", encoding="utf-8") as file:
    json.dump(profit_compared, file, indent=4)

df = pd.DataFrame(profit_compared.items(),columns=["product_category", "net_profit"])
#print(df)

x_values = categories
y_values = [dict_category_profit[category] for category in categories]

plt.bar(x_values, y_values, color="skyblue")
plt.title("Стовпчикова діаграма")
plt.xlabel("Product Category")
plt.ylabel("Net Profit")

plt.axhline(y=average_profit, color="red", linestyle="-")
plt.show()

