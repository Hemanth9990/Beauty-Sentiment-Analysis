
import pandas as pd

# Load datasets
products = pd.read_csv("data/raw/product_data.csv")
reviews = pd.read_csv("data/raw/review_data.csv")

# 1. Check data types
print("DATA TYPES")
print(reviews.dtypes)

# 2. Check duplicate records
print("\nDUPLICATE RECORDS")
print("Duplicate reviews:", reviews.duplicated().sum())
print("Duplicate review IDs:", reviews["review_id"].duplicated().sum())

# 3. Check rating distribution
print("\nRATING DISTRIBUTION")
print(reviews["rating_value"].value_counts().sort_index())

# 4. Check existing review labels
print("\nREVIEW LABEL DISTRIBUTION")
print(reviews["label"].value_counts())

# 5. Check product labels
print("\nPRODUCT LABEL DISTRIBUTION")
print(products["label"].value_counts())

# 6. Display actual customer reviews
print("\nSAMPLE CUSTOMER REVIEWS")
print(reviews[["title", "text", "rating_value"]].head(10).to_string())

# 7. Check product names
print("\nSAMPLE PRODUCT NAMES")
print(products["name"].head(10).to_string())

print("\nEnd of the program")
