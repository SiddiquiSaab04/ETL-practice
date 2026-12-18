import pandas as pd
from src.extraction.fetch_data import fetch_products

data = fetch_products()

products = data["products"]

print(type(products))
print(len(products))

df = pd.DataFrame(products)

df