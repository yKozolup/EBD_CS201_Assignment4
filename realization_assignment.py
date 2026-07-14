import csv

with open("global_sales.csv", "r", encoding="UTF-8") as csvfile:
    list_of_dictionaries = list(csv.DictReader(csvfile))

import json
with open("regional_tariffs.json", "r", encoding="UTF-8") as jsonfile:
    dictionary = json.load(jsonfile)

for data in list_of_dictionaries:
    try:
        data["quantity"] = int(data["quantity"])
    except ValueError:
        data["quantity"] = 0
    try:
        data["revenue"] = float(data["revenue"])
    except ValueError:
        data["revenue"] = 0

for region in dictionary:
    try:
        dictionary[region] = float(dictionary[region])
    except ValueError:
        dictionary[region] = 0

for data in list_of_dictionaries:
    tariff = dictionary.get(data["region"])
    data["net_profit"] = round(data["revenue"] - (data["revenue"]*(tariff/100)), 2)

with open("cleaned_sales_updated.csv", "w", encoding="UTF-8", newline ="") as file:
    columns = list(list_of_dictionaries[0].keys())
    writer = csv.DictWriter(file, fieldnames=columns)
    writer.writeheader()
    writer.writerows(list_of_dictionaries)

new_dictionary = {}

for product in list_of_dictionaries:
    if product["product_category"] not in new_dictionary:
        new_dictionary[product["product_category"]] = 0
    new_dictionary[product["product_category"]] = round(new_dictionary[product["product_category"]] + product["net_profit"], 2)


average_net_profit = sum(new_dictionary.values())/len(new_dictionary)
successful = list(filter(lambda x: x[1] > average_net_profit, new_dictionary.items()))
sorted_successful = dict(sorted(successful, key=lambda x: x[1], reverse=True))

with open("top_categories.json", "w", encoding="UTF-8", ) as file:
    json.dump(sorted_successful, file, indent=2, ensure_ascii=False)

import pandas as pd
df = pd.DataFrame(sorted_successful.items(), columns=["product_category", "net_profit"])
print("--- DataFrame ---")
print(df)

import matplotlib.pyplot as plt
plt.figure(figsize=(7.0, 5.0))
bars = plt.bar(df["product_category"], df["net_profit"] / 1_000_000, color="pink")
plt.title("Top Products Net Profit")
plt.xlabel("Product Category")
plt.ylabel("Net Profit (Millions, $)")
plt.grid(axis='y', linestyle='--')

for bar in bars:
    height = bar.get_height()
    label_text = f"{height:.2f}M$"
    plt.text(
        bar.get_x() + bar.get_width() / 2,  # координата X (по центру стовпчика)
        height,  # координата Y (верхівка стовпчика)
        label_text,  # текст підпису
        ha="center",  # вирівнювання по центру
        va="bottom",  # розмістити трохи вище лінії стовпчика
        fontsize=10,  # розмір шрифту
        fontweight="bold"  # жирний шрифт
    )
plt.show()