
import pandas as pd

products = pd.read_csv("data/processed/products_cleaned.csv")

# Find duplicate product names
duplicates = products[
    products["name"].duplicated(keep=False)
]

# Select one example with multiple records
sample_name = "Protini™ Polypeptide Firming Refillable Moisturizer"

sample = products[products["name"] == sample_name]

print("PRODUCT NAME:", sample_name)

print("\nTOTAL RECORDS:", len(sample))

print("\nALL RECORDS:")

print(
    sample[
        [
            "name",
            "brand",
            "category",
            "price",
            "aggregate_rating",
            "label"
        ]
    ].to_string(index=False)
)

print("\nEnd of the program")
