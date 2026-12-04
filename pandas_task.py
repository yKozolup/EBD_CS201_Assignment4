import pandas as pd
import json
import matplotlib.pyplot as plt
with open("top_categories.json", "r", encoding="utf-8") as file:
    top_categories = dict(json.load(file))

pandass = pd.DataFrame(top_categories.items(), columns=["Category", "Profit"])
print(pandass)

plt.figure(figsize=(8, 5))
plt.bar(pandass["Category"], pandass["Profit"], color="#2bc0a1", width=0.6, edgecolor="#1a856f")
plt.title("Топ-категорії з прибутком вище середнього", fontsize=14, fontweight="bold")
plt.xlabel("Категорія товару", fontsize=11)
plt.ylabel("Прибуток, ₴", fontsize=11)
plt.ticklabel_format(style='plain', axis='y')
plt.tight_layout()
plt.show()