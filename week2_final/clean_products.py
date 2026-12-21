
import pandas as pd

# Load product dataset
products = pd.read_csv("data/raw/product_data.csv")

print("ORIGINAL PRODUCT DATA")
print("Total products:", len(products))

# Step 1: Remove exact duplicates
products = products.drop_duplicates()

print("\nAfter removing duplicates:")
print("Total products:", len(products))

# Step 2: Clean text columns
text_columns = [
    "name",
    "brand",
    "category",
    "description",
    "label"
]

for column in text_columns:
    products[column] = products[column].fillna("").astype(str).str.strip()

# Step 3: Convert price into numeric values
products["price"] = pd.to_numeric(
    products["price"],
    errors="coerce"
)

# Step 4: Convert ratings into numeric values
products["aggregate_rating"] = pd.to_numeric(
    products["aggregate_rating"],
    errors="coerce"
)

# Step 5: Check missing values
print("\nMISSING VALUES:")
print(products.isnull().sum())

# Step 6: Save cleaned product data
products.to_csv(
    "data/processed/products_cleaned.csv",
    index=False
)

print("\nCleaned product dataset saved!")

print("\nFINAL PRODUCT DATA:")
print(products.shape)

print("\nEnd of the program")
