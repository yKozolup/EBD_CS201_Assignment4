import json
import csv
import pandas as pd

list_of_dictionaries = []

with open(r'C:\EBD_CS201_Assignment4_KyryloIovenko\global_sales.csv', 'r') as csvfile:
    reader = csv.DictReader(csvfile)
    for row in reader:
        if row['quantity'] == 'N/A':
            row['quantity'] = 0
        else:
            row['quantity'] = int(row['quantity'])
        if row['revenue'] == 'N/A':
            row['revenue'] = 0.0
        else:
            row['revenue'] = float(row['revenue'])
        list_of_dictionaries.append(row)
with open(r'C:\EBD_CS201_Assignment4_KyryloIovenko\regional_tariffs.json', 'r') as jsonfile:
    dictionary = json.load(jsonfile)
    for region, tariff in dictionary.items():
        if tariff == 'N/A':
            dictionary[region] = 0.0
        else:
            dictionary[region] = float(tariff)
for row in list_of_dictionaries:
    x = row['region']
    if x in dictionary:
        cur_tariff = dictionary[x]
        row['net_profit'] = row['revenue'] - (row['revenue'] * (cur_tariff/100))
        row['net_profit'] = round(row['net_profit'],2)
with open(r'C:\EBD_CS201_Assignment4_KyryloIovenko\clean_sales_updated.csv', 'w', newline='') as clean_csvfile:
    writer = csv.DictWriter(clean_csvfile, fieldnames=['transaction_id','date','region','product_category','quantity','revenue','net_profit'])
    writer.writeheader()
    writer.writerows(list_of_dictionaries)

profit_per_category = {}
quantity_per_category = {}
with open(r'C:\EBD_CS201_Assignment4_KyryloIovenko\clean_sales_updated.csv', 'r') as csvfile_clean:
    clean_reader = csv.DictReader(csvfile_clean)
    for row in clean_reader:
        cur_category = row['product_category']
        if not cur_category in profit_per_category:
            profit_per_category[cur_category] = 0
        profit_per_category[cur_category] += float(row['net_profit'])

        if not cur_category in quantity_per_category:
            quantity_per_category[cur_category] = 0
        quantity_per_category[cur_category] += int(row['quantity'])

suma_values = 0
for values in profit_per_category.values():
    suma_values += values

average_profit = suma_values/len(profit_per_category)

filtered_categories = [category for category in profit_per_category if profit_per_category[category] > average_profit]

filtered_categories.sort(key=lambda x: profit_per_category[x], reverse=True)


final_categories = {}
for category in filtered_categories:
    final_categories[category] = profit_per_category[category]


with open(r'C:\EBD_CS201_Assignment4_KyryloIovenko\top_categories.json', 'w') as top_categories_json:
    json.dump(final_categories, top_categories_json, indent=4)


data = pd.DataFrame(list(final_categories.items()), columns=['Category', 'Net profit'])
print(data)




