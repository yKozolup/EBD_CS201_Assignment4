import json
import csv
import pandas as pd
import matplotlib.pyplot as plt

with open("regional_tariffs.json") as json_file:
    dictionary = json.load(json_file)
    for rate in dictionary:
        if dictionary[rate] == "N/A":
            dictionary[rate] = 0
        dictionary[rate] = float(dictionary[rate])
        #Зчитав дані з json файлу, перевів у float, застеріг від N/A, перетворивши на 0

new_list = []
with open("global_sales.csv") as csv_file:
    reader = csv.DictReader(csv_file)
    name_rows = reader.fieldnames + ["net_profit"]
    for row in reader:
        if row["quantity"] == "N/A":
            row["quantity"] = 0
        row["quantity"] = float(row["quantity"])
        if row["revenue"] == "N/A":
            row["revenue"] = 0
        row["revenue"] = float(row["revenue"])
        rate = dictionary.get(row["region"], 0)
        row["net_profit"] = row["revenue"] - (row["revenue"] * (rate / 100))
            #порахував нет профіт для кожного об'єкта
        new_list.append(row)
        #Зчитав CSV-файл, додав новий стовпець net_profit, застеріг від N/A, перетворивши на 0

with open("cleaned_sales_updated.csv", "w", encoding="utf-8") as new_file:
    writer = csv.DictWriter(new_file, fieldnames=name_rows)
    writer.writeheader()
    writer.writerows(new_list)
    # створив новий файл для очищених даних.
net_dict = {}
for row in new_list:
    product = row["product_category"]
    profit = row["net_profit"]
    #виокремив потрібні стовпці у змінні
    if product in net_dict:
        net_dict[product] += profit
    else:
        net_dict[product] = profit

length = len(net_dict) #Довжина
values = net_dict.values() #Значення
avarage = sum(values) / length # Середнє

filtered = {category: profit for category, profit in net_dict.items() if profit > avarage}
#Відфільтровані категорії
filtered_sorted = dict(sorted(filtered.items(), key=lambda item: item[1], reverse=True))
#Відсортовані фільтровані дані за спаданням

with open("top_categories.json", "w", encoding="utf-8") as file: #Новий файл Json
    json.dump(filtered_sorted, file, indent=4, ensure_ascii=False) #Зберіг відфільтровані дані у json

df = pd.DataFrame(list(filtered_sorted.items()), columns=["Category", "Net Profit"]) #Файл Pandas(DataFrame) з двома ствопцями для візуалізації
df["Net Profit"] = df["Net Profit"].round(2) #Округлення даних

print(df) #Виведення таблиці
df.plot(kind="bar", x  = "Category", y = "Net Profit", color = "blue", legend = False)
plt.title("Категорії за чистим прибутком")
plt.xlabel("Category")
plt.ylabel("Profit ($)")
plt.xticks(rotation=0)
plt.show()
#Візуалізація в стовпчасту діаграму, форматування у приємніший вигляд.