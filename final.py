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
