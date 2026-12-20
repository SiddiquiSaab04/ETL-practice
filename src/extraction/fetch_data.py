import json
from pathlib import Path

import requests

API_URL = "https://dummyjson.com/products"


def fetch_products(limit=10):
    all_products = []
    skip = 0
    total = None

    while total is None or skip < total:
        response = requests.get(
            API_URL,
            params={
                "limit": limit,
                "skip": skip
            },
            timeout=30
        )
        response.raise_for_status()
        data = response.json()

        page = data["products"]
        if not page:
            break

        all_products.extend(page)
        total = data["total"]
        skip += len(page)

    print(f"Fetched {len(all_products)} products in {-(-len(all_products) // limit)} page(s)")
    return {"products": all_products, "total": len(all_products)}


def save_raw_data(data):
    output_path = Path("data/raw/product.json")
    with open(output_path, "w") as file:
        json.dump(data, file, indent=4)

    print("Raw data save successfully")
