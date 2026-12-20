import json
from pathlib import Path

import requests

API_URL = "https://dummyjson.com/products"


def fetch_products(limit=10, last_id=0):
    all_products = []
    skip = 0
    total = None

    while total is None or skip < total:
        response = requests.get(
            API_URL,
            params={"limit": limit, "skip": skip},
            timeout=30
        )
        response.raise_for_status()
        data = response.json()

        page = data["products"]
        if not page:
            break

        # Filter: sirf id > last_id wale products
        new_page = [p for p in page if p.get("id", 0) > last_id]
        all_products.extend(new_page)
        
        total = data["total"]
        skip += len(page)

    print(f"Fetched {len(all_products)} new products")
    return {"products": all_products, "total": len(all_products)}


def save_raw_data(data):
    output_path = Path("data/raw/product.json")
    with open(output_path, "w") as file:
        json.dump(data, file, indent=4)

    print("Raw data save successfully")
