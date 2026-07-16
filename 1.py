import csv
import json

with open("global_sales.csv", "r", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    data = list(reader)
    for row in data:
        try:
            row["quantity"] = int(row["quantity"])
        except ValueError:
            row["quantity"] = 0
        try:
            row["revenue"] = float(row["revenue"])
        except ValueError:
            row["revenue"] = 0

with open("regional_tariffs.json", "r", encoding="utf-8") as f:
    regional_tariffs = json.load(f)
    for region, tarrif in regional_tariffs.items():
        try:
            regional_tariffs[region] = float(tarrif)
        except ValueError:
            regional_tariffs[region] = 0

for row in data:
    row["net_profit"]=round(row["revenue"]-(row["revenue"]*(regional_tariffs[row["region"]]/100)),2)

with open("cleaned_sales_updated.csv", "w", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["transaction_id" ,"date", "region", "product_category" ,"quantity" ,"revenue", "net_profit"])
    writer.writeheader()
    writer.writerows(data)

category_profit = {}
for row in data:
    category = row["product_category"]
    category_profit[category] = round(category_profit.get(category, 0) + row["net_profit"], 2)

av_net_profit = sum(category_profit.values())/len(category_profit)

top_earners = [(pr, cat) for (cat, pr) in category_profit.items() if pr > av_net_profit]
top_earners.sort(reverse=True)

top_earners_dict = {}
for pr, cat in top_earners:
    top_earners_dict[cat] = pr

with open("top_categories.json", "w", newline="", encoding="utf-8") as f:
    json.dump(top_earners_dict, f, indent=4)

import pandas as pd
data_frame = pd.DataFrame(top_earners_dict.items(), index=range(1, len(list(top_earners_dict.items()))+1), columns=["product category", "net profit"])
print(data_frame)

import matplotlib.pyplot as plt
plt.bar(data_frame["product category"], data_frame["net profit"], width=0.6, color=["#F2619C", "#E7BEF8", "#93ABD9", "#EDE986"], edgecolor=["#E7BEF8", "#F2619C", "#EDE986", "#93ABD9"], linewidth=2)
plt.title("Top earned categories")
plt.xlabel("product category")
plt.ylabel("net profit")
plt.show()




# Використовуючи Matplotlib, побудуйте базовий bar chart (стовпчасту діаграму), яка відображає прибуток цих топ-категорій.
# Додайте заголовок, підписи осей та зробіть графік приємним для сприйняття.




