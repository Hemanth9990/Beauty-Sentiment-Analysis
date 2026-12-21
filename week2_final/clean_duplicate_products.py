
import pandas as pd

# Read cleaned product dataset
products = pd.read_csv(
    "data/processed/products_cleaned.csv"
)

print("ORIGINAL PRODUCT ROWS:", len(products))

# Group identical products using name and brand
cleaned_products = (
    products.groupby(
        ["name", "brand"],
        as_index=False,
        dropna=False
    )
    .agg({
        "category": "first",
        "description": "first",
        "price": "first",
        "currency": "first",
        "review_count": "first",
        "aggregate_rating": "first",
        "best_rating": "first",
        "label": lambda x: ", ".join(
            sorted(set(x.dropna().astype(str)))
        )
    })
)

print("\nCLEANED PRODUCT ROWS:", len(cleaned_products))

print("\nDUPLICATE PRODUCT NAMES REMAINING:")
print(cleaned_products["name"].duplicated().sum())

# Save the cleaned dataset
cleaned_products.to_csv(
    "data/processed/products_unique.csv",
    index=False
)

print("\nFile saved: data/processed/products_unique.csv")

print("\nEnd of the program")
