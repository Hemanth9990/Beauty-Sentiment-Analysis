
import pandas as pd

# Load datasets
products = pd.read_csv(
    "data/processed/products_unique.csv"
)

reviews = pd.read_csv(
    "data/processed/reviews_cleaned.csv"
)

print("PRODUCT DATA:", products.shape)
print("REVIEW DATA:", reviews.shape)

# Find product names that belong to multiple records
duplicate_names = products[
    products["name"].duplicated(keep=False)
]["name"].unique()

print("\nAMBIGUOUS PRODUCT NAMES:")
print(duplicate_names)

# Keep only products with unique names
unique_products = products[
    ~products["name"].isin(duplicate_names)
].copy()

print("\nUNAMBIGUOUS PRODUCTS:", len(unique_products))

# Merge reviews with unambiguous products
merged_data = pd.merge(
    reviews,
    unique_products,
    left_on="item_reviewed",
    right_on="name",
    how="left",
    suffixes=("_review", "_product"),
    validate="many_to_one",
    indicator=True
)

# Check results
print("\nMERGED DATA:", merged_data.shape)

print("\nMATCHING STATUS:")
print(merged_data["_merge"].value_counts())

matched = (merged_data["_merge"] == "both").sum()
unmatched = (merged_data["_merge"] == "left_only").sum()

print("\nMATCHED REVIEWS:", matched)
print("UNMATCHED REVIEWS:", unmatched)

print("\nREVIEWS BEFORE MERGE:", len(reviews))
print("ROWS AFTER MERGE:", len(merged_data))

# Save merged dataset
merged_data.to_csv(
    "data/processed/merged_beauty_data.csv",
    index=False
)

# Save unmatched reviews separately for investigation
unmatched_reviews = merged_data[
    merged_data["_merge"] == "left_only"
].copy()

unmatched_reviews.to_csv(
    "outputs/unmatched_reviews.csv",
    index=False
)

print("\nMerged dataset saved successfully.")
print("Unmatched reviews saved successfully.")

print("\nEnd of the program")
