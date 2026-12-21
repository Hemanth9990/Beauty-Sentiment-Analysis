
import pandas as pd

# Load merged dataset
df = pd.read_csv(
    "data/processed/merged_beauty_data.csv"
)

print("TOTAL REVIEWS:", len(df))

# Remove reviews without ratings
df = df.dropna(subset=["rating_value"]).copy()

# Create sentiment based on ratings
def classify_sentiment(rating):

    if rating <= 2:
        return "Negative"

    elif rating == 3:
        return "Neutral"

    else:
        return "Positive"


# Apply sentiment classification
df["sentiment"] = df["rating_value"].apply(
    classify_sentiment
)

# Display sentiment distribution
print("\nSENTIMENT DISTRIBUTION:")

print(df["sentiment"].value_counts())

# Calculate sentiment percentages
print("\nSENTIMENT PERCENTAGES:")

print(
    df["sentiment"]
    .value_counts(normalize=True)
    .mul(100)
    .round(2)
)

# Save results
df.to_csv(
    "data/processed/sentiment_analysis.csv",
    index=False
)

print("\nSentiment analysis completed!")
print("File saved successfully.")

print("\nEnd of the program")
