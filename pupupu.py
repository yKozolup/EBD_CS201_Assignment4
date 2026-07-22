import json
import csv
import pandas as pd
import matplotlib.pyplot as plt

with open("regional_tariffs.json", "r", encoding="utf-8") as file:
    data = json.load(file)

with open("global_sales.csv","r",encoding="utf-8") as file:
    reader =csv.DictReader(file)
    sales_list = list(reader)

# Перевірити значення у словнику тарифів: якщо там є "N/A", замінити на 0,
# а решту перетворити на дробові числа (float)
for region,value in data.items():
    try:
        data[region] = float(value)
    except (ValueError, TypeError):
        data[region] = 0.0

for dicts in sales_list:
    try:
            dicts["quantity"]=int(dicts["quantity"])
    except (ValueError, TypeError):
            dicts["quantity"] = 0
    try:
            dicts["revenue"]=float(dicts["revenue"])
    except (ValueError, TypeError):
            dicts["revenue"] = 0.0

# Оновлення даних: Пройдіться по списку продажів і розрахуйте для кожної транзакції нову колонку net_profit (чистий прибуток).
# Формула: net_profit = revenue - (revenue * (tariff / 100))
# Увага: Тариф беріть зі зчитаного JSON-файлу за ключем region.
for dicts in sales_list:
    region=dicts["region"]
    revenue=dicts["revenue"]
    tariff=data.get(region,0.0)
    dicts["net_profit"]= round(revenue - (revenue * (tariff / 100)),2)
with open("cleaned_sales_updated.csv", "w", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=sales_list[0].keys())
    writer.writeheader()
    writer.writerows(sales_list)


# Аналітика (Новий масив даних): Створіть новий порожній словник. Пройдіться по оновлених продажах
# і підрахуйте сумарний чистий прибуток (net_profit) для кожної категорії товарів (product_category).
new_sales_dict = {}
for i in sales_list:
    if i["product_category"] not in new_sales_dict:
        new_sales_dict[i["product_category"]] = 0.0
    new_sales_dict[i["product_category"]]+=i["net_profit"]
new_sales_dict = {category: round(net_profit, 2) for category,net_profit in new_sales_dict.items()}

# Розрахуйте середній прибуток серед усіх категорій. Використовуючи базову функцію filter (або list comprehension),
# залиште лише ті категорії, прибуток яких більший за середній.
average_profit= sum(new_sales_dict.values()) / len(new_sales_dict)
updated_dict={category:net_profit for category, net_profit in new_sales_dict.items() if net_profit>average_profit}

# Відсортуйте успішні категорії за спаданням прибутку (використайте функцію sorted або метод sort).
top_categories= dict(sorted(updated_dict.items(), key=lambda data: data[1], reverse=True))
with open("top_categories.json", "w", encoding="utf-8") as file:
    json.dump(top_categories, file, indent=4)

df = pd.DataFrame(top_categories.items(), columns=["Category", "Net Profit"])
print(df.to_string(index=False))


fig, aboba = plt.subplots()

aboba.bar(df["Category"], df["Net Profit"], color='#ffb3d9')
aboba.set_title("Чистий прибуток за категоріями")
aboba.set_xlabel("Категорії")
aboba.set_ylabel("Прибуток")

fig1, aboba2 = plt.subplots()
max_profit = max(top_categories.values())
aboba2.plot(df["Category"], df["Net Profit"], marker="o",color="#E75480")
aboba2.set_title("Чистий прибуток за категоріями")
aboba2.set_xlabel("Категорії")
aboba2.set_ylabel("Прибуток")
aboba2.set_ylim(bottom=0, top=max_profit * 1.1)
plt.show()