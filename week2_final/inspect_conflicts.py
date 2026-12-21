
import pandas as pd

# Load review dataset
reviews = pd.read_csv("data/raw/review_data.csv")

# Find duplicated review IDs
duplicates = reviews[
    reviews["review_id"].duplicated(keep=False)
]

# Find IDs having different review texts
text_counts = duplicates.groupby("review_id")["text"].nunique()

conflicting_ids = text_counts[text_counts > 1].index

# Extract conflicting records
conflicts = duplicates[
    duplicates["review_id"].isin(conflicting_ids)
]

print("TOTAL CONFLICTING REVIEW IDs:")
print(len(conflicting_ids))

print("\nSAMPLE CONFLICTING REVIEWS:")

print(
    conflicts[
        ["review_id", "rating_value", "title", "text"]
    ].head(20).to_string(index=False)
)

# Save conflicting records
conflicts.to_csv(
    "outputs/conflicting_reviews.csv",
    index=False
)

print("\nConflicting reviews saved successfully.")
print("\nEnd of the program")
