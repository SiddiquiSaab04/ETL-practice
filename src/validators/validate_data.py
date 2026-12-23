import logging

import pandas as pd


def validate_products(df):
    """Galat rows alag karo, sahi rows wapas do."""

    # Har rule: True matlab row galat hai
    rules = {
        "missing product_id": df["product_id"].isna(),
        "missing product_name": df["product_name"].isna(),
        "negative price": df["product_price"] < 0,
        "negative stock": df["available_stock"] < 0,
        "rating not 0-5": (df["rating"] < 0) | (df["rating"] > 5),
        "duplicate product_id": df["product_id"].duplicated(),
    }

    invalid = pd.Series(False, index=df.index)  # shuru mein sab sahi
    for reason, bad_rows in rules.items():
        count = bad_rows.sum()
        if count:
            logging.warning(f"{count} rows rejected: {reason}")
        invalid = invalid | bad_rows

    valid_df = df[~invalid]
    logging.info(f"Validation: {len(valid_df)} valid, {invalid.sum()} rejected")
    return valid_df
