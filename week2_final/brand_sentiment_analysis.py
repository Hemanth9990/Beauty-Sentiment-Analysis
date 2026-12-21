
import pandas as pd

# Load sentiment dataset
df = pd.read_csv(
    "data/processed/sentiment_analysis.csv"
)

# Remove reviews without brand names
df = df.dropna(subset=["brand"]).copy()

# Group reviews by brand and sentiment
brand_sentiment = pd.crosstab(
    df["brand"],
    df["sentiment"]
)

# Calculate total reviews per brand
brand_sentiment["Total Reviews"] = (
    brand_sentiment.sum(axis=1)
)

# Calculate positive sentiment percentage
brand_sentiment["Positive %"] = (
    brand_sentiment["Positive"]
    / brand_sentiment["Total Reviews"]
    * 100
).round(2)

# Calculate negative sentiment percentage
brand_sentiment["Negative %"] = (
    brand_sentiment["Negative"]
    / brand_sentiment["Total Reviews"]
    * 100
).round(2)

# Calculate average rating
average_rating = (
    df.groupby("brand")["rating_value"]
    .mean()
    .round(2)
)

brand_sentiment["Average Rating"] = average_rating

# Sort brands by positive percentage
brand_sentiment = brand_sentiment.sort_values(
    by="Positive %",
    ascending=False
)

# Display top 10 brands
print("\nTOP 10 BRANDS BY POSITIVE SENTIMENT:")

print(
    brand_sentiment.head(10).to_string()
)

# Display bottom 10 brands
print("\nBOTTOM 10 BRANDS BY POSITIVE SENTIMENT:")

print(
    brand_sentiment.tail(10).to_string()
)

# Save results
brand_sentiment.to_csv(
    "data/processed/brand_sentiment.csv"
)

print("\nBrand sentiment analysis completed!")
print("Results saved successfully.")

print("\nEnd of the program")

# Consider brands with at least 50 reviews
reliable_brands = brand_sentiment[
    brand_sentiment["Total Reviews"] >= 50
].copy()

# Sort by positive sentiment percentage
reliable_brands = reliable_brands.sort_values(
    by="Positive %",
    ascending=False
)

print("\nTOP 10 BRANDS WITH AT LEAST 50 REVIEWS:")

print(reliable_brands.head(10).to_string())

print("\nBOTTOM 10 BRANDS WITH AT LEAST 50 REVIEWS:")

print(reliable_brands.tail(10).to_string())

# Save reliable brand results
reliable_brands.to_csv(
    "data/processed/reliable_brand_sentiment.csv"
)
