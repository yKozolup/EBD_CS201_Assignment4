import csv
import json
import pandas as pd
import matplotlib.pyplot as plt

# Зчитайте дані з CSV у список словників (list of dictionaries),
# а дані з JSON — у звичайний словник (dictionary).

sales = []

with open("global_sales.csv", "r", encoding="UTF-8") as file:
    reader = csv.DictReader(file)
# Читання CSV: Найзручніше читати таблиці за допомогою csv.DictReader.
# Він автоматично розпізнає перший рядок як ключі для словників
    for row in reader:
        sales.append(row)

with open("regional_tariffs.json", "r", encoding="UTF-8") as file:
    tariffs = json.load(file)

# Очищення даних (Data Cleaning): У сирих базах часто бувають пропуски.
# Пройдіться по ваших даних.
# Якщо у колонках quantity, revenue (у CSV)
# або у тарифах (в JSON) зустрічається значення "N/A", замініть його на числовий 0.
# Переведіть усі числа в числовий тип (float або int).

for region in tariffs:
    if tariffs[region] == "N/A":
        tariffs[region] = 0
    else:
        tariffs[region] = float(tariffs[region])

for sale in sales:
    if sale["quantity"] == "N/A":
        sale["quantity"] = 0
    else:
        sale["quantity"] = int(sale["quantity"])

for sale in sales:
    if sale["revenue"] == "N/A":
        sale["revenue"] = 0
    else:
        sale["revenue"] = float(sale["revenue"])


# Оновлення даних:
# Пройдіться по списку продажів і розрахуйте для кожної транзакції
# нову колонку net_profit (чистий прибуток).
# Формула: net_profit = revenue - (revenue * (tariff / 100))
# Увага: Тариф беріть зі зчитаного JSON-файлу за ключем region.

for sale in sales:
    region = sale["region"]
    tariff = tariffs.get(region, 0)
    revenue = sale["revenue"]
    # можна було б використати round для зручності
    net_profit = revenue - (revenue * (tariff / 100))
    sale["net_profit"] = net_profit

# Збережіть цей оновлений масив транзакцій (з новою колонкою) у новий файл cleaned_sales_updated.csv.
columns = [
    "transaction_id",
    "date",
    "region",
    "product_category",
    "quantity",
    "revenue",
    "net_profit"
]
with open("cleaned_sales_updated.csv", "w", encoding="UTF-8") as file:
    writer = csv.DictWriter(file, fieldnames=columns)
    writer.writeheader() # Обов'язково записуємо заголовки колонок
    writer.writerows(sales)  # Записуємо всі словники зі списку sales

# Аналітика (Новий масив даних):
# Створіть новий порожній словник.
# Пройдіться по оновлених продажах і підрахуйте сумарний чистий прибуток (net_profit)
# для кожної категорії товарів (product_category).

category_profit = {}

for sale in sales:
    category = sale["product_category"]
    if category not in category_profit:
        category_profit[category] = 0
    current_profit = category_profit[category]
    current_profit = current_profit + sale["net_profit"]
    category_profit[category] = current_profit




# Розрахуйте середній прибуток серед усіх категорій.
# Використовуючи базову функцію filter (або list comprehension),
# залиште лише ті категорії, прибуток яких більший за середній.

# середній прибуток:
sum_profit = 0
for category in category_profit:
    sum_profit = sum_profit + category_profit[category]
average_profit = sum_profit / len(category_profit)

# ств новий словник
top_categories = {}
# фільтрація
top_categories = dict(filter(lambda x: x[1] > average_profit, category_profit.items()))
# Відсортуйте успішні категорії за спаданням прибутку (використайте функцію sorted або метод sort).
# від найбільшого до найменшого за це відповідає reverse=True
top_categories = dict(sorted(top_categories.items(), key=lambda x: x[1], reverse=True))

# Збережіть цей принципово новий, агрегований набір даних у файл top_categories.json.
with open("top_categories.json", "w", encoding="UTF-8") as file:
    json.dump(top_categories, file, indent=4)


# Візуалізація: Передайте ваш фінальний відфільтрований словник топ-категорій у Pandas DataFrame
# (лише для гарного виведення на екран) та виведіть цю таблицю.
dt = pd.DataFrame(top_categories.items(), columns=["category", "Net Profit"])
print(dt)

# Використовуючи Matplotlib, побудуйте базовий bar chart (стовпчасту діаграму),
# яка відображає прибуток цих топ-категорій.
# Додайте заголовок, підписи осей та зробіть графік приємним для сприйняття.

fig, ax = plt.subplots()
# subplots() - це функція бібліотеки Matplotlib. Вона створює місце, де буде малюватися графік.
# Після її виклику Python створює: вікно графіка, координатну площину
# fig - це все полотно
ax.bar(top_categories.keys(), top_categories.values())
# ключі на осі х, прибуток на у
ax.set_title("Top Product Categories")
# назва графіка
ax.set_xlabel("Category")
ax.set_ylabel("Net Profit")

plt.show()

