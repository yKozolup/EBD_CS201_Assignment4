import csv
import json


def read_sales_csv(filepath):
    sales = []
    with open(filepath, mode="r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            sales.append(dict(row))
    return sales


def read_tariffs_json(filepath):
    with open(filepath, mode="r", encoding="utf-8") as f:
        tariffs = json.load(f)
    return tariffs

def clean_sales(sales):
    # here i clean the N/A values, teacher say we need do this manually
    cleaned = []
    for row in sales:
        new_row = dict(row)

        qty_raw = new_row.get("quantity", "0")
        if qty_raw in ("N/A", "", None):
            new_row["quantity"] = 0
        else:
            new_row["quantity"] = int(float(qty_raw))

        rev_raw = new_row.get("revenue", "0")
        if rev_raw in ("N/A", "", None):
            new_row["revenue"] = 0.0
        else:
            new_row["revenue"] = float(rev_raw)

        cleaned.append(new_row)
    return cleaned


def clean_tariffs(tariffs):
    cleaned = {}
    for region, tariff in tariffs.items():
        if tariff in ("N/A", "", None):
            cleaned[region] = 0.0
        else:
            cleaned[region] = float(tariff)
    return cleaned

def calculate_net_profit(sales, tariffs):
    updated_sales = []
    for row in sales:
        new_row = dict(row)
        region = new_row.get("region")
        tariff = tariffs.get(region, 0.0)
        revenue = new_row["revenue"]
        net_profit = revenue - (revenue * (tariff / 100))
        new_row["net_profit"] = round(net_profit, 2)
        updated_sales.append(new_row)
    return updated_sales


def save_sales_csv(sales, filepath):
    if not sales:
        return
    fieldnames = list(sales[0].keys())
    with open(filepath, mode="w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(sales)

