import csv
import json

local_sales = []

with open("global_sales.csv", "r", encoding="utf-8") as file: #Відкриваємо файл по рідеру
    reader = csv.DictReader(file)
    for row in reader: #Додаємо все у словник
        local_sales.append(row)

    for row in local_sales: #Шукаємо N/A
        if row["quantity"] == "N/A":
            row["quantity"] = 0
        if row["revenue"] == "N/A":
            row["revenue"] = 0
        row["quantity"] = int(row["quantity"])
        row["revenue"] = float(row["revenue"])


with open("regional_tariffs.json", "r", encoding="utf-8") as file:
    tariffs = json.load(file) #Додаємо у словник
    for region in tariffs:
        if tariffs[region] == "N/A": #Шукаємо N/A
            tariffs[region] = 0
        tariffs[region] = float(tariffs[region])

for row in local_sales:
    tariff = tariffs[row["region"]]  #Регіон з джейсон
    row["net_profit"] = row["revenue"] - (row["revenue"] * (tariff / 100))

columns = ["transaction_id", "date", "region", "product_category", "quantity", "revenue", "net_profit"]

with open("cleaned_sales_updated.csv", "w", encoding="utf-8", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=columns)
    writer.writeheader()  #Заголовки колонок
    writer.writerows(local_sales)  #Всі рядки даних

