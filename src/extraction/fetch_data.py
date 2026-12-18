import requests
import json
from pathlib import Path

API_URL = "https://dummyjson.com/products?limit=10"

def fetch_products():
    response = requests.get(API_URL)
    response.raise_for_status()
    data = response.json()
    return data

def save_raw_data(data):
    output_path = Path("data/raw/product.json")
    with open(output_path,"w") as file:
        json.dump(data,file,indent = 4)

    print("Raw data save successfully")