import csv
import json #імпортували модулі для роботи з csv та json файлами
import pandas as pd #імпортували моудль для роботи з таблицями
import matplotlib.pyplot as plt

with open("global_sales.csv", "r", encoding="utf-8") as file: #відкрили файл для читання і зробили список словників, де словник це рядок таблиці, а ключі в цьому словнику це назви колонок
    global_sales_data = list(csv.DictReader(file))

with open("regional_tariffs.json", "r", encoding="utf-8") as file: #відкрили файл для читання і зробили словник, який зрозумілий мові пайтон
    regional_tariffs_data = json.load(file)

for elem in global_sales_data: #для елемента(словника) в списку перетворюємо значення за ключем в числовий тип данних. Якщо значення відміне від числа, то ми замінюємо його на 0. Так робимо для двох колонок
    try:
        elem["quantity"] = float(elem["quantity"])
    except ValueError:
        elem["quantity"] = 0
        elem["quantity"] = float(elem["quantity"])

    try:
        elem["revenue"] = float(elem["revenue"])
    except ValueError:
        elem["revenue"] = 0
        elem["revenue"] = float(elem["revenue"])

for key,value in regional_tariffs_data.items(): #значення за ключем перетворюємо в числовий тип данних. Якщо значення відміне від числа, то перетворюємо його на 0
    try:
        regional_tariffs_data[key] = float(regional_tariffs_data[key])
    except ValueError:
        regional_tariffs_data[key] = 0
        regional_tariffs_data[key] = float(regional_tariffs_data[key])

for elem in global_sales_data: #розраховуємо чистий прибуток для кожного рядка таблиці, і округ.ємо до трьох знаків пісял коми
    elem["net_profit"] = round(elem["revenue"] - (elem["revenue"]*(regional_tariffs_data[elem["region"]])/100), 3)

columns = global_sales_data[0].keys() #беремо ключі з першого словника, бо це будуть майбутні назви для колонов в новій таблиці

with open("cleaned_sales_updated.csv", "w", encoding="utf-8", newline="") as file: #відкриваємо файл для запису, записуємо назви колонок, записуємо рядки в файл(таблицю)
    writer = csv.DictWriter(file, fieldnames=columns)
    writer.writeheader()
    writer.writerows(global_sales_data)

category_profit = {}
# category_quantity = {}
for elem in global_sales_data: #для кожнох категорії знахожимо суму чистого прибутку, додаємо всі значення категорії, якщо такої категорії ще немає, то створюємо її
    try:
        category_profit[elem["product_category"]] += elem["net_profit"]
    except KeyError:
        category_profit[elem["product_category"]] = elem["net_profit"]

# цей шматок працює, якщо більше за середній прибуток на категорію а не загальний середній прибуток по всіх категоріях
    # try:
    #     category_quantity[elem["product_category"]] += elem["quantity"]
    # except KeyError:
    #     category_quantity[elem["product_category"]] = elem["quantity"]

# successful_products = [elem for elem in global_sales_data if elem["net_profit"] > category_profit[elem["product_category"]]/category_quantity[elem["product_category"]]]

"""
ми тут за допомогою ліст компріхеншн створюємо список словників, у яких прибуток
вищий за середнє значення прибутку зі всіх категорій
потім сортуємо за значенням в словниках, що складаються з однієї пари ключ : значення, 
тобто за нет_профітом
sort по дефолту сортує від меншого до більшого, а нам треба навпаки, тому параметр реверс тру
"""
successful_products = [{key:value} for key,value in category_profit.items() if value > sum(category_profit.values())/len(category_profit.keys())]
successful_products.sort(key=lambda x:list(x.values())[0],reverse=True)

successful_products_dict = {}
for elem in successful_products: #перетворили список словників, в один словник для запису в json
    successful_products_dict[list(elem.keys())[0]] = round(list(elem.values())[0],2)

# створили файл, де записали успішні категорії
with open("top_categories.json", "w", encoding="utf-8") as file:
    json.dump(successful_products_dict, file, indent=4)

# створили таблицю з колонками категорія / чистий прибуток, і записали рядки, які в коді є парами ключ значення
# такий обʼєкт треба для запису в json
df = pd.DataFrame(
    successful_products_dict.items(),
    columns=["product_category", "net_profit"]
)
print(df)

# створили графік(стовпчаста діаграма), по вісі Х назва категорії, по У чистий прибуток
fig,ax = plt.subplots()
ax.bar(df["product_category"], df["net_profit"], color="lightpink")
ax.set_title("Top products' net profit")
ax.set_xlabel("product category")
ax.set_ylabel("net profit")
plt.show()