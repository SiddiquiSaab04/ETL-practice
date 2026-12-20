
import json
from src.extraction.fetch_data import (
    fetch_products,
    save_raw_data)
from src.transformation.transform_data import (
    transform_products
)    
from src.loading.db_connection import get_connection

from src.loading.load_data import create_products_table
from src.loading.load_data import load_products
from src.loading.load_data import get_last_product_id
from src.transformation.transform_data import get_new_products

def main():
    from src.loading.load_data import get_last_product_id
    last_id = get_last_product_id()
    print(f"Loading products after ID {last_id}")

    products_data = fetch_products(last_id=last_id)
    # print(type(products_data))
    # print(products_data.keys())

    products = products_data["products"]

    # print(type(products))
    # print(len(products))
    # print("\nFirst product:")
    # print(json.dumps(products[0], indent=4))
    

    save_raw_data(products_data)
    products_df = transform_products(products_data)
    if products_df is None:
        print("No changes.")
        return

    with get_connection() as connection:
        result = connection.exec_driver_sql("SELECT version();")
        print(result.fetchone())

    # create_products_table()
    load_products()
    

if __name__ == "__main__":
    main()
