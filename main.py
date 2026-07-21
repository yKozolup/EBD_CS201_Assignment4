import csv
import json
import pandas as pd
import matplotlib.pyplot as plt


global_sales = []
regional_tariffs = {}

# витяг даних
with open("global_sales.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    for row in reader:
        global_sales.append (row)


with open("regional_tariffs.json", "r", encoding="utf-8") as file:
    regional_tariffs = json.load(file)

# очищення від N/A та переведення в числа
for row in global_sales:
    if row['quantity'] == "N/A":
        row['quantity'] = 0
    row['quantity'] = int(row['quantity'])
    if row['revenue'] == "N/A":
        row['revenue'] = 0
    row['revenue'] = float(row['revenue'])

for region in regional_tariffs:
    if regional_tariffs[region] == "N/A":
        regional_tariffs[region] = 0


# підрахунок net_profit та запис нового масиву у файл
for transaction in global_sales:
    tariff = transaction['region']
    transaction['net_profit'] = transaction['revenue'] - (transaction['revenue'] * (regional_tariffs[tariff] / 100))

columns = global_sales[0].keys()
with open("cleaned_sales_updated.csv", "w", encoding="utf-8", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=columns)
    writer.writeheader()
    writer.writerows(global_sales)


#підрахунок прибутку за категоріями, середнє, фільтрація, сортування
sum_net_profit = {}

for purchase in global_sales:
    try :
        sum_net_profit[purchase['product_category']] += purchase['net_profit']
    except KeyError:
        sum_net_profit[purchase['product_category']] = purchase['net_profit']



average_profit = sum(sum_net_profit.values()) / len(sum_net_profit)

high_profit = dict(filter(lambda item: item[1] > average_profit, sum_net_profit.items()))

high_profit = sorted(high_profit.items(), key = lambda item: item[1], reverse = True)


with open("top_categories.json", "w", encoding="utf-8") as file:
    json.dump(dict(high_profit), file, indent=4)


#Візуалізація

df = pd.DataFrame(high_profit, columns=['Category', 'Net Profit'])
print(df)

high_profit = dict(high_profit)
plt.bar(high_profit.keys(), high_profit.values(), width=0.8, align='center')

plt.title("Топ категорій за прибутком")
plt.xlabel("Категорія")
plt.ylabel("Прибуток")


plt.show()