
import pandas as pd

# Load dataset
df = pd.read_csv("data/reviews.csv")

print("========== DATASET SUMMARY ==========")
print("Total Reviews:", len(df))
print("Total Columns:", len(df.columns))

print("\n========== IMPORTANT COLUMNS ==========")

keywords = ["review", "rating", "product", "brand", "title"]

for column in df.columns:
    if any(word in column.lower() for word in keywords):
        print("\nColumn Name:", column)
        print("Sample Values:")
        print(df[column].head(2).to_string(index=False))

print("\n========== END ==========")
