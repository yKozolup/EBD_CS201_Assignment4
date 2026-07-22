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