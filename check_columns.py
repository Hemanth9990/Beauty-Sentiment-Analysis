
import pandas as pd

# Load dataset
df = pd.read_csv("data/reviews.csv")

print("========== ALL COLUMN NAMES ==========")

for column in df.columns:
    print(column)

print("\n========== IMPORTANT COLUMNS ==========")

keywords = [
    "review",
    "rating",
    "product",
    "brand",
    "category",
    "title"
]

for column in df.columns:
    if any(word in column.lower() for word in keywords):
        print("\nColumn:", column)
        print(df[column].head(3).to_string(index=False))

print("\n========== FIRST 3 RECORDS ==========")

print(df.head(3).to_string())

print("\nEnd of the program")
