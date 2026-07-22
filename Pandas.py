import pandas as pd
import json
import matplotlib.pyplot as plt
with open("top_categories.json", "r", encoding="utf-8") as file:
    top_categories = dict(json.load(file))
pandas_v= pd.DataFrame(top_categories.items(), columns=["Category", "Profit"])
pandas_v["Profit"] = pandas_v["Profit"] / 1000
pandas_v = pandas_v.sort_values(by="Profit", ascending=False)
print(pandas_v)
plt.figure(figsize=(12,6))
bars=plt.bar(pandas_v["Category"], pandas_v["Profit"],width=0.6,color = "coral",edgecolor="navy")
plt.bar_label(bars, padding=3, fmt='%.0f', fontsize=10)
plt.xlabel("Категорія товару",fontsize=10)
plt.ylabel("Прибуток (тис.) $",fontsize=10)
plt.title("Топ-категорії за прибутком",fontsize=14,fontweight="bold")
plt.ticklabel_format(style="plain", axis="y")
plt.grid(axis="y", linestyle="--", alpha=0.7)
plt.tight_layout()
plt.show()