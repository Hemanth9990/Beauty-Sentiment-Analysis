import pandas as pd
from pathlib import Path

# Project folders
base = Path(__file__).resolve().parent.parent
data = base / "data"
output = base / "week3" / "outputs"
output.mkdir(exist_ok=True)

# Load datasets
products = pd.read_csv(data / "product_data.csv")
reviews = pd.read_csv(data / "review_data.csv")

print("ORIGINAL PRODUCT RECORDS:", len(products))
print("ORIGINAL REVIEW RECORDS:", len(reviews))

# Remove duplicate records
products = products.drop_duplicates()
reviews = reviews.drop_duplicates()

# Handle missing review values
reviews["title"] = reviews["title"].fillna("No Title")
reviews["text"] = reviews["text"].fillna("")

# Standardize text
products["brand"] = products["brand"].str.strip()
products["category"] = products["category"].str.strip()
reviews["title"] = reviews["title"].str.strip()

# Convert publication date
reviews["date_published"] = pd.to_datetime(
    reviews["date_published"], errors="coerce"
)

# Save cleaned datasets
products.to_csv(output / "products_cleaned.csv", index=False)
reviews.to_csv(output / "reviews_cleaned.csv", index=False)

# Display final results
print("\nCLEANED PRODUCT RECORDS:", len(products))
print("CLEANED REVIEW RECORDS:", len(reviews))

print("\nREMAINING PRODUCT MISSING VALUES:")
print(products.isnull().sum())

print("\nREMAINING REVIEW MISSING VALUES:")
print(reviews.isnull().sum())

print("\nDUPLICATE REVIEWS:", reviews.duplicated().sum())

print("\nDATA CLEANING COMPLETED SUCCESSFULLY")