import json
import csv

def clean_number(value):
    text = str(value).strip()
    if text == "" or text.upper() == "N/A":
        return 0
    if "." in text:
        return float(text)
    return int(text)

def read_sales(path):
    with open(path, "r", encoding="utf-8", newline="") as f:
        return [row for row in csv.DictReader(f)]

def read_tariffs(path):
    with open(path, "r", encoding="utf-8", newline="") as f:
        return json.load(f)

def clean_tariffs(raw_tariffs):
    cleaned = {}
    for region, tariff in raw_tariffs.items():
        cleaned[region] = clean_number(tariff)
    return cleaned

def clean_sales(sales):
    for row in sales:
        row["quantity"] = clean_number(row["quantity"])
        row["revenue"] = clean_number(row["revenue"])
    return sales

def add_net_profit(sales, tariffs):
    for row in sales:
        tariff = tariffs.get(row["region"], 0)
        revenue = row["revenue"]
        row["net_profit"] = round(revenue - (revenue * (tariff / 100)), 2)
    return sales

def write_cleaned_csv(sales, path):
    fieldnames = list(sales[0].keys())
    with open(path, "w", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(sales)

def build_top_categories(sales):
    totals ={}
    for row in sales:
        category = row["product_category"]
        totals[category] = totals.get(category, 0) + row["net_profit"]

    average = sum(totals.values()) / len(totals)

    above = dict(filter(lambda item: item[1] > average, totals.items()))

    ordered = dict(sorted(above.items(), key=lambda item: item[1], reverse=True))

    ordered = {category: round(profit, 2) for category, profit in ordered.items()}

    return ordered

def write_top_categories(top, path):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(top, f, ensure_ascii=False, indent=4)

sales = read_sales("global_sales.csv")
tariffs = read_tariffs("regional_tariffs.json")
tariffs = clean_tariffs(tariffs)
sales = clean_sales(sales)
sales = add_net_profit(sales, tariffs)
write_cleaned_csv(sales, "cleaned_sales_updated.csv")
top = build_top_categories(sales)
print(top)
write_top_categories(top, "top_categories.json")
print("Новий файл top_categories.json")