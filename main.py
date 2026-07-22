import json
import csv
import pandas as pd
import matplotlib.pyplot as plt

with open('regional_tariffs.json', 'r', encoding='utf8') as file:
    dictionary = json.load(file)


with open('global_sales.csv', 'r', encoding='utf8') as file:
    list_of_dictionaries = list(csv.DictReader(file))


for region, tariffs in dictionary.items():
    if tariffs == 'N/A':
        dictionary[region] = 0
    else:
        dictionary[region] = float(tariffs)


for quantity in list_of_dictionaries:
    if quantity['quantity'] == 'N/A':
        quantity['quantity'] = 0
    else:
        quantity['quantity'] = int(quantity['quantity'])


for rev in list_of_dictionaries:
    if rev['revenue'] == 'N/A':
        rev['revenue'] = 0
    else:
        rev['revenue'] = float(rev['revenue'])


for row in list_of_dictionaries:
    tariff = dictionary[row['region']]
    net_profit = row['revenue'] - (row['revenue']*(tariff/100))
    row['net_profit'] = net_profit


with open('cleaned_sales_updated.csv', 'w', encoding='utf8', newline='') as file:
    columns = list(list_of_dictionaries[0].keys())
    writer = csv.DictWriter(file, fieldnames=columns)
    writer.writeheader()
    writer.writerows(list_of_dictionaries)


sum_net_profit = {}
for net_profit in list_of_dictionaries:
    if net_profit['product_category'] not in sum_net_profit:
        sum_net_profit[net_profit['product_category']] = net_profit['net_profit']
    else:
        sum_net_profit[net_profit['product_category']] += net_profit['net_profit']


avg_net_profit = sum(sum_net_profit.values()) / len(sum_net_profit.keys())
new_net_profit = {category: summ for category, summ in sum_net_profit.items() if summ > avg_net_profit}


sorted_new_net_ptofit = sorted(new_net_profit.items(), key= lambda x:x[1], reverse=True)
sorted_new_net_ptofit = dict(sorted_new_net_ptofit)


with open('top_categories.json', 'w', encoding='utf8') as file:
    json.dump(sorted_new_net_ptofit, file, indent=4)


df = pd.DataFrame(sorted_new_net_ptofit.items(), columns=['Category', 'Net profit'])
print(df)



plt.bar(df['Category'], df['Net profit'], color='purple')
plt.title('Top categories')
plt.xlabel('Category')
plt.ylabel('Net profit')
plt.show()

# fig, ax = plt.subplots()
# ax.bar(df['Category'], df['Net profit'], color='purple')
# ax.set_title('Top categories')
# ax.set_xlabel('Category')
# ax.set_ylabel('Net profit')
# plt.show()