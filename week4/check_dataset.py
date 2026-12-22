import pandas as pd

products = pd.read_csv("../week3/outputs/products_cleaned.csv")
reviews = pd.read_csv("../week3/outputs/reviews_cleaned.csv")

print("PRODUCT DATASET")
print("Shape:", products.shape)
print("\nColumns:")
print(products.columns.tolist())
print("\nFirst 5 Records:")
print(products.head())

print("\nREVIEW DATASET")
print("Shape:", reviews.shape)
print("\nColumns:")
print(reviews.columns.tolist())
print("\nFirst 5 Records:")
print(reviews.head())

print("\nPRODUCT DATA TYPES:")
print(products.dtypes)

print("\nREVIEW DATA TYPES:")
print(reviews.dtypes)