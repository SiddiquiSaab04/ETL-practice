import pandas as pd

def transform_products(data):
    products = data["products"]
    df = pd.DataFrame(products)
    # print(df.head())
    required_columns = [
    "id",
    "title",
    "price",
    "category",
    "stock",
    "rating"
     ]  
    df = df[required_columns]
    # check duplicates 
    # print(df.duplicated().sum()) -> 0
    df = df.drop_duplicates()
    df = df.drop_duplicates(subset=["id"])
    # check null
    # print(df.isna().sum()) -> 0
    required_fields = [
    "id",
    "title"
    ]
    df = df.drop_duplicates(subset=required_fields)
    # print(df.isnull().sum())
    # print(df.dtypes)
    df["price"] = pd.to_numeric(
    df["price"],
    errors="coerce")
    # print(df["price"].isnull().sum())
#     # Check invalid prices
#     invalid_prices = df[df["price"] < 0]

#   # Check invalid stock
#     invalid_stock = df[df["stock"] < 0]

#     print("Invalid prices:", len(invalid_prices))
#     print("Invalid stock:", len(invalid_stock))
    df = df.rename(columns={
    "id": "product_id",
    "title": "product_name",
    "price": "product_price",
    "stock": "available_stock"
    })
    print(df.columns.tolist())
    from pathlib import Path

    output_path = Path("data/processed/products.csv")

    df.to_csv(output_path, index=False)

    print("Transformed data saved successfully!")
    return df
