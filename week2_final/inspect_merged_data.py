
import pandas as pd

# Load merged dataset
df = pd.read_csv(
    "data/processed/merged_beauty_data.csv"
)

print("DATASET SHAPE:", df.shape)

print("\nCOLUMN NAMES:")
print(df.columns.tolist())

print("\nSAMPLE REVIEWS:")
print(
df[
    [
        "brand",
        "rating_value",
        "title",
        "text",
        "label_review",
        "label_product"
    ]
]
    .head(10).to_string(index=False)
)

print("\nRATING DISTRIBUTION:")
print(df["rating_value"].value_counts().sort_index())

print("\nMISSING BRAND VALUES:")
print(df["brand"].isna().sum())

print("\nEND OF THE PROGRAM")
