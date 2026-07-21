import json
import csv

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
