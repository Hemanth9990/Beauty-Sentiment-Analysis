
import pandas as pd

print("====================================")
print(" BEAUTY CUSTOMER DATA CLEANING")
print("====================================")

# Load original dataset
df = pd.read_csv("data/reviews.csv")

print("\nOriginal Dataset Shape:")
print(df.shape)

# Check important columns
required_columns = ["review_text", "rating"]

for column in required_columns:
    if column not in df.columns:
        raise ValueError(f"Missing required column: {column}")

# Select useful columns that actually exist
possible_columns = [
    "productId",
    "brandName",
    "displayName",
    "rating",
    "title",
    "review_text"
]

selected_columns = [
    col for col in possible_columns if col in df.columns
]

clean_df = df[selected_columns].copy()

print("\nSelected Columns:")
print(clean_df.columns.tolist())

# Count missing values
print("\nMissing Values Before Cleaning:")
print(clean_df.isnull().sum())

# Remove rows without customer reviews
clean_df = clean_df.dropna(subset=["review_text"])

# Remove empty reviews and extra spaces
clean_df["review_text"] = (
    clean_df["review_text"].astype(str).str.strip()
)

clean_df = clean_df[
    clean_df["review_text"] != ""
].copy()

# Remove duplicate reviews
if "productId" in clean_df.columns:
    clean_df = clean_df.drop_duplicates(
        subset=["productId", "review_text"]
    )
else:
    clean_df = clean_df.drop_duplicates(
        subset=["review_text"]
    )

# Convert rating into numeric values
clean_df["rating"] = pd.to_numeric(
    clean_df["rating"], errors="coerce"
)

# Display final results
print("\nCleaned Dataset Shape:")
print(clean_df.shape)

print("\nMissing Values After Cleaning:")
print(clean_df.isnull().sum())

print("\nFirst Five Cleaned Reviews:")
print(clean_df.head().to_string(index=False))

# Save cleaned dataset
clean_df.to_csv(
    "data/cleaned_reviews.csv",
    index=False
)

print("\nCleaned dataset saved successfully!")
print("\nEnd of the program")
