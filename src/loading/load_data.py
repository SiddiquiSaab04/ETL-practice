import pandas as pd
from sqlalchemy import text

from src.loading.db_connection import get_connection

INSERT_QUERY = text("""
    INSERT INTO products (
        product_id, product_name, product_price,
        category, available_stock, rating
    )
    VALUES (
        :product_id, :product_name, :product_price,
        :category, :available_stock, :rating
    )
    ON CONFLICT (product_id) DO UPDATE SET
        product_name    = EXCLUDED.product_name,
        product_price   = EXCLUDED.product_price,
        category        = EXCLUDED.category,
        available_stock = EXCLUDED.available_stock,
        rating          = EXCLUDED.rating
""")


def create_products_table():

    query = """
    CREATE TABLE IF NOT EXISTS products (
        product_id INTEGER PRIMARY KEY,
        product_name VARCHAR(255) NOT NULL,
        product_price NUMERIC(10, 2),
        category VARCHAR(100),
        available_stock INTEGER,
        rating NUMERIC(3, 2)
    );
    """

    with get_connection() as connection:
        connection.exec_driver_sql(query)
        connection.commit()

    print("Products table created successfully!")

def create_staging_products_table():
    query = """
    CREATE TABLE IF NOT EXISTS products_staging (
        staging_id SERIAL PRIMARY KEY,
        run_id VARCHAR(36) NOT NULL,
        product_id INTEGER NOT NULL,
        product_name VARCHAR(255) NOT NULL,
        product_price NUMERIC(10, 2),
        category VARCHAR(100),
        available_stock INTEGER,
        rating NUMERIC(3, 2) ,
        loaded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )    
    """
    with get_connection() as connection:
        connection.exec_driver_sql(query)
        connection.commit()
        print("Staging table created successfully!")

def load_products():
    df = pd.read_csv("data/processed/products.csv")

    with get_connection() as connection:
        connection.execute(INSERT_QUERY, df.to_dict(orient="records"))
        connection.commit()
        total = connection.execute(text("SELECT count(*) FROM products")).scalar()

    print(f"{len(df)} rows processed, products table now has {total} rows")

def get_last_product_id():
    query = """
    SELECT COALESCE(MAX(product_id),0)
    FROM PRODUCTS
    """
    with get_connection() as connection:
        result = connection.exec_driver_sql(query)
        last_id = result.scalar()
    return last_id

def load_new_products(df):
    if df.empty:
        print("No new products to load.")
        return

    with get_connection() as connection:
        df.to_sql(
            name="products",
            con=connection,
            if_exists="append",
            index=False
        )
        connection.commit()

    print(f"{len(df)} new products loaded successfully.")


def load_staging_products(df, run_id):

    if df.empty:
        print("No products to stage.")
        return

    staging_df = df.copy()
    staging_df["run_id"] = run_id

    with get_connection() as connection:
        staging_df.to_sql(
            name="products_staging",
            con=connection,
            if_exists="append",
            index=False
        )
        connection.commit()

    print(f"{len(staging_df)} products inserted into staging.")


def merge_staging_to_products(run_id):
    query = text("""
        INSERT INTO products (
            product_id,
            product_name,
            product_price,
            category,
            available_stock,
            rating
        )
        SELECT
            product_id,
            product_name,
            product_price,
            category,
            available_stock,
            rating
        FROM products_staging
        WHERE run_id = :run_id

        ON CONFLICT (product_id)
        DO UPDATE SET
            product_name = EXCLUDED.product_name,
            product_price = EXCLUDED.product_price,
            category = EXCLUDED.category,
            available_stock = EXCLUDED.available_stock,
            rating = EXCLUDED.rating;
    """)

    with get_connection() as connection:
        connection.execute(query, {"run_id": run_id})
        connection.commit()

    print("Staging data merged into products successfully!")
