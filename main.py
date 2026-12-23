import logging
import uuid
from src.extraction.fetch_data import fetch_products, save_raw_data
from src.transformation.transform_data import (
    transform_products,
    get_new_products
)
from src.validators.validate_data import validate_products
from src.loading.load_data import (
    create_products_table,
    create_staging_products_table,
    get_last_product_id,
    load_new_products,
    load_staging_products,
    merge_staging_to_products
)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def run_pipeline():

    try:
        logging.info("ETL Pipeline started")
        run_id = str(uuid.uuid4())


        # Step 1: Create table
        create_products_table()
        create_staging_products_table()

        # Step 2: Extract
        raw_data = fetch_products(limit=10)
        save_raw_data(raw_data)
        logging.info("Extraction completed")

        # Step 3: Transform
        df = transform_products(raw_data)
        logging.info("Transformation completed")

        # Step 3.5: Validate
        df = validate_products(df)

        # Step 4: Incremental filtering
        last_id = get_last_product_id()
        new_products = get_new_products(df, last_id)
        load_staging_products(df, run_id)
        merge_staging_to_products(run_id)

        # Step 5: Load
        load_new_products(new_products)

        logging.info("ETL Pipeline completed successfully")

    except Exception:
        logging.exception("ETL Pipeline failed")
        raise


if __name__ == "__main__":
    run_pipeline()