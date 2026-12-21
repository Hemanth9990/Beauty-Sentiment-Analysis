
import pandas as pd

products = pd.read_csv("data/processed/products_cleaned.csv")
reviews = pd.read_csv("data/processed/reviews_cleaned.csv")

# Check duplicate product names
print("TOTAL PRODUCTS:", len(products))

print("\nUNIQUE PRODUCT NAMES:")
print(products["name"].nunique())

print("\nDUPLICATE PRODUCT NAMES:")
print(products["name"].duplicated().sum())

# Display products with repeated names
duplicate_products = products[
    products["name"].duplicated(keep=False)
]

print("\nSAMPLE DUPLICATE PRODUCTS:")
print(
    duplicate_products[
        ["name", "brand", "category", "label"]
    ].head(20).to_string(index=False)
)

# Check review-product matching
product_names = set(products["name"].dropna())

matched = reviews["item_reviewed"].isin(product_names)

print("\nTOTAL REVIEWS:", len(reviews))
print("MATCHED REVIEWS:", matched.sum())
print("UNMATCHED REVIEWS:", (~matched).sum())

print("\nEnd of the program")
