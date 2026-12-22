import pandas as pd
import os

# Load cleaned datasets
products = pd.read_csv("../week3/outputs/products_cleaned.csv")
reviews = pd.read_csv("../week3/outputs/reviews_cleaned.csv")

# Create output folder
os.makedirs("engineered_data", exist_ok=True)

# Price classification
products["price_category"] = pd.cut(
    products["price"],
    bins=[-float("inf"), 30, 60, float("inf")],
    labels=["Budget", "Mid-range", "Premium"]
)

# Product rating classification
products["rating_category"] = pd.cut(
    products["aggregate_rating"],
    bins=[-float("inf"), 2, 3, 4, float("inf")],
    labels=["Low", "Average", "Good", "Excellent"]
)

# Review sentiment classification
reviews["sentiment"] = reviews["rating_value"].apply(
    lambda x: "Positive" if x >= 4
    else "Neutral" if x == 3
    else "Negative"
)

# Extract date features
reviews["date_published"] = pd.to_datetime(
    reviews["date_published"], errors="coerce"
)

reviews["review_year"] = reviews["date_published"].dt.year
reviews["review_month"] = reviews["date_published"].dt.month

# Save engineered datasets
products.to_csv(
    "engineered_data/products_engineered.csv", index=False
)

reviews.to_csv(
    "engineered_data/reviews_engineered.csv", index=False
)

# Display results
print("FEATURE ENGINEERING RESULTS")
print("=" * 40)

print("\nPRICE CATEGORY DISTRIBUTION:")
print(products["price_category"].value_counts())

print("\nRATING CATEGORY DISTRIBUTION:")
print(products["rating_category"].value_counts())

print("\nSENTIMENT DISTRIBUTION:")
print(reviews["sentiment"].value_counts())

print("\nREVIEWS BY YEAR:")
print(reviews["review_year"].value_counts().sort_index())

print("\nFeature engineering completed successfully.")