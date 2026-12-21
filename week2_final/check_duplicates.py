
import pandas as pd

# Load review dataset
reviews = pd.read_csv("data/raw/review_data.csv")

print("TOTAL REVIEWS:", len(reviews))

# Count unique review IDs
print("\nUNIQUE REVIEW IDS:")
print(reviews["review_id"].nunique())

# Display duplicated IDs
duplicates = reviews[
    reviews["review_id"].duplicated(keep=False)
]

print("\nDUPLICATED REVIEW ID SAMPLES:")
print(
    duplicates[
        ["review_id", "rating_value", "title", "text"]
    ].head(15).to_string(index=False)
)

# Check whether duplicated IDs have different text
print("\nUNIQUE TEXTS PER REVIEW ID:")

text_counts = duplicates.groupby("review_id")["text"].nunique()

print(text_counts.value_counts())

print("\nEnd of the program")
