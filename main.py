
import json
from src.extraction.fetch_data import (
    fetch_products,
    save_raw_data)
from src.transformation.transform_data import (
    transform_products
)    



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




if __name__ == "__main__":
    main()
