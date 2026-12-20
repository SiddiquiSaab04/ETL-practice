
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


def main():

    products_data = fetch_products()
    # print(type(products_data))
    # print(products_data.keys())

    products = products_data["products"]

    # print(type(products))
    # print(len(products))
    # print("\nFirst product:")
    # print(json.dumps(products[0], indent=4))
    

    save_raw_data(products_data)
    transform_products(products_data)

    with get_connection() as connection:
        result = connection.exec_driver_sql("SELECT version();")
        print(result.fetchone())

    # create_products_table()
    load_products()
    last_id = get_last_product_id()
    print("Last processed product ID:", last_id)

if __name__ == "__main__":
    main()
