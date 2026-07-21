import csv as csv
from csv import DictReader



with open("global_sales.csv", 'r') as f:
    dict_reader = DictReader(f)
    list_of_dict_global_sales = list(dict_reader)
    print(list_of_dict_global_sales)


import json

with open('regional_tariffs.json', 'r') as file:
        reg_list_json = json.load(file)

for region, value in reg_list_json.items():
    if value == "N/A":
        reg_list_json[region] = 0
print(reg_list_json)



for row in list_of_dict_global_sales:
    for key, value in row.items():
        if value == "N/A":
            row[key] = 0


for row in list_of_dict_global_sales:
    if "quantity" in row:
        row["quantity"] = int(row["quantity"])

for row_sec  in list_of_dict_global_sales:
    if "revenue" in row_sec:
        row_sec["revenue"] = float(row_sec["quantity"])
print(list_of_dict_global_sales)

with open("cleaned_sales_updated.csv", mode="w", newline="", encoding="utf-8") as file:
    for row_for_cvc in list_of_dict_global_sales:
        row_for_cvc["net_profit"] = row_for_cvc["revenue"] - (row_for_cvc["revenue"] * (reg_list_json[row_for_cvc["region"]] / 100))

    writer = csv.DictWriter(file, fieldnames=list_of_dict_global_sales[0].keys())
    writer.writeheader()
    writer.writerows(list_of_dict_global_sales)


new_dic = {}

for row_profit in list_of_dict_global_sales:
     if row_profit["product_category" ] in new_dic:
        new_dic[row_profit["product_category"]] += row_profit["net_profit"]
     else:
        new_dic[row_profit["product_category"]] = row_profit["net_profit"]

average = (sum(new_dic.values()) / len(new_dic))
successful_categories = list(filter(lambda item: item[1] > average, new_dic.items()))
sorted_categories = sorted(successful_categories, key=lambda item: item[1], reverse=True)

with open('top_categories.json', 'w') as file:
    json.dump(sorted_categories, file)

import pandas as pd

df = pd.DataFrame(sorted_categories, columns=["категорія", "прибуток"])
print(df)

import matplotlib.pyplot as plt

plt.bar(df["категорія"], df["прибуток"])
plt.title("Відсортований прибуток за категоріями")
plt.xlabel("Назви категорій")
plt.ylabel("Прибуток категорії")
plt.xticks(rotation=45)
plt.show()