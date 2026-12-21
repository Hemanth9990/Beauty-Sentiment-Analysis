
import pandas as pd
import nltk
from nltk.sentiment import SentimentIntensityAnalyzer

# Download VADER sentiment dictionary
nltk.download("vader_lexicon")

# Initialize sentiment analyzer
sia = SentimentIntensityAnalyzer()

# Load cleaned review dataset
df = pd.read_csv(
    "data/processed/sentiment_analysis.csv"
)

print("TOTAL REVIEWS:", len(df))

# Handle missing review text
df["text"] = df["text"].fillna("").astype(str)

# Calculate sentiment scores
def analyze_sentiment(text):
    return sia.polarity_scores(text)["compound"]

# Apply sentiment analysis
df["text_sentiment_score"] = df["text"].apply(
    analyze_sentiment
)

# Classify text sentiment
def classify_sentiment(score):
    if score >= 0.05:
        return "Positive"
    elif score <= -0.05:
        return "Negative"
    else:
        return "Neutral"

df["text_sentiment"] = df["text_sentiment_score"].apply(
    classify_sentiment
)

# Display sentiment distribution
print("\nTEXT SENTIMENT DISTRIBUTION:")
print(df["text_sentiment"].value_counts())

# Display sentiment percentages
print("\nTEXT SENTIMENT PERCENTAGES:")
print(
    df["text_sentiment"]
    .value_counts(normalize=True)
    .mul(100)
    .round(2)
)

# Display sample results
print("\nSAMPLE REVIEW RESULTS:")
print(
    df[
        ["rating_value", "sentiment",
         "text_sentiment_score", "text_sentiment"]
    ].head(10).to_string(index=False)
)

# Save processed dataset
df.to_csv(
    "data/processed/text_sentiment_analysis.csv",
    index=False
)

print("\nText sentiment analysis completed!")
print("File saved successfully.")
print("\nEnd of the program")
