import pandas as pd
import json
with open("top_categories.json", "r", encoding="utf-8") as file:
    top_categories = dict(json.load(file))

pandas = pd.DataFrame(top_categories.items(), columns=["category", "net_profit"])
print(pandas)