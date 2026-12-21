
import pandas as pd

# Load original review dataset
reviews = pd.read_csv("data/raw/review_data.csv")

print("ORIGINAL DATASET")
print("Total records:", len(reviews))

# Step 1: Remove exact duplicate rows
reviews = reviews.drop_duplicates()

print("\nAfter removing exact duplicates:")
print("Total records:", len(reviews))

# Step 2: Remove extra spaces from text columns
reviews["title"] = reviews["title"].fillna("").astype(str).str.strip()
reviews["text"] = reviews["text"].fillna("").astype(str).str.strip()

# Step 3: Remove records with empty review text
reviews = reviews[reviews["text"] != ""]

print("\nAfter removing empty review texts:")
print("Total records:", len(reviews))

# Step 4: Convert date column
reviews["date_published"] = pd.to_datetime(
    reviews["date_published"],
    errors="coerce"
)

# Step 5: Convert rating column
reviews["rating_value"] = pd.to_numeric(
    reviews["rating_value"],
    errors="coerce"
)

# Step 6: Check missing values
print("\nMISSING VALUES AFTER CLEANING")
print(reviews.isnull().sum())

# Step 7: Save cleaned dataset
reviews.to_csv(
    "data/processed/reviews_cleaned.csv",
    index=False
)

print("\nCleaned dataset saved successfully!")

print("\nFINAL DATASET SHAPE:")
print(reviews.shape)

print("\nEnd of the program")
