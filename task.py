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

def aggregate_profit_by_category(sales):
    category_profit = {}
    for row in sales:
        category = row["product_category"]
        profit = row["net_profit"]
        if category in category_profit:
            category_profit[category] += profit
        else:
            category_profit[category] = profit

    category_profit = {cat: round(val, 2) for cat, val in category_profit.items()}
    return category_profit


def filter_top_categories(category_profit):
    # use filter and sorted like teacher want, no external library here
    values = list(category_profit.values())
    average_profit = sum(values) / len(values) if values else 0

    top_items = list(
        filter(lambda item: item[1] > average_profit, category_profit.items())
    )

    top_items_sorted = sorted(top_items, key=lambda item: item[1], reverse=True)

    top_categories = {cat: profit for cat, profit in top_items_sorted}
    return top_categories, average_profit


def save_top_categories_json(top_categories, filepath):
    with open(filepath, mode="w", encoding="utf-8") as f:
        json.dump(top_categories, f, ensure_ascii=False, indent=4)

def display_and_plot(top_categories):
    # pandas only for showing table nice, matplotlib for the chart
    import pandas as pd
    import matplotlib.pyplot as plt

    df = pd.DataFrame(
        list(top_categories.items()),
        columns=["product_category", "net_profit"]
    )
    print("\nTop categories by net profit:")
    print(df.to_string(index=False))

    plt.figure(figsize=(9, 6))
    bars = plt.bar(df["product_category"], df["net_profit"], color="#4C72B0")

    plt.title("Top product categories by net profit")
    plt.xlabel("Product category")
    plt.ylabel("Net profit")
    plt.xticks(rotation=30, ha="right")
    plt.grid(axis="y", linestyle="--", alpha=0.5)

    for bar in bars:
        height = bar.get_height()
        plt.text(bar.get_x() + bar.get_width() / 2, height,
                  f"{height:,.0f}", ha="center", va="bottom", fontsize=9)

    plt.tight_layout()
    plt.savefig("top_categories_chart.png", dpi=150)
    plt.show()

def main():
    sales_raw = read_sales_csv("global_sales.csv")
    tariffs_raw = read_tariffs_json("regional_tariffs.json")

    sales_clean = clean_sales(sales_raw)
    tariffs_clean = clean_tariffs(tariffs_raw)

    sales_updated = calculate_net_profit(sales_clean, tariffs_clean)
    save_sales_csv(sales_updated, "cleaned_sales_updated.csv")
    print(f"Saved {len(sales_updated)} transactions to cleaned_sales_updated.csv")

    category_profit = aggregate_profit_by_category(sales_updated)
    top_categories, average_profit = filter_top_categories(category_profit)
    print(f"\nAverage profit per category: {round(average_profit, 2)}")

    save_top_categories_json(top_categories, "top_categories.json")
    print(f"Saved {len(top_categories)} top categories to top_categories.json")

    display_and_plot(top_categories)


if __name__ == "__main__":
    main()