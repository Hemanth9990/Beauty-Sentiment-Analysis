
import pandas as pd

# Read product dataset
products = pd.read_csv("data/raw/product_data.csv")

# Read review dataset
reviews = pd.read_csv("data/raw/review_data.csv")

# Display product information
print("PRODUCT DATA")
print(products.head())
print(products.columns)
print(products.shape)

print("\nREVIEW DATA")
print(reviews.head())
print(reviews.columns)
print(reviews.shape)

# Check missing values
print("\nMissing values in reviews:")
print(reviews.isnull().sum())
