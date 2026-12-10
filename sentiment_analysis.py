
import pandas as pd
import matplotlib.pyplot as plt
from textblob import TextBlob

print("========================================")
print(" BEAUTY CUSTOMER SENTIMENT ANALYSIS")
print("========================================")

# Step 1: Load cleaned dataset
df = pd.read_csv("data/cleaned_reviews.csv")

# Step 2: Define sentiment function
def analyze_sentiment(review):

    score = TextBlob(str(review)).sentiment.polarity

    if score > 0:
        return "Positive"

    elif score < 0:
        return "Negative"

    else:
        return "Neutral"


# Step 3: Calculate sentiment
df["Polarity"] = df["review_text"].apply(
    lambda review: TextBlob(str(review)).sentiment.polarity
)

df["Sentiment"] = df["review_text"].apply(
    analyze_sentiment
)

# Step 4: Display sentiment results
print("\nCUSTOMER SENTIMENT RESULTS")

print(
    df[["review_text", "Polarity", "Sentiment"]]
    .head(10)
    .to_string(index=False)
)

# Step 5: Count sentiments
print("\nSENTIMENT DISTRIBUTION")

sentiment_counts = df["Sentiment"].value_counts()

print(sentiment_counts)

# Step 6: Calculate percentages
print("\nSENTIMENT PERCENTAGES")

sentiment_percentages = (
    df["Sentiment"].value_counts(normalize=True) * 100
)

print(sentiment_percentages.round(2))

# Step 7: Compare ratings with sentiments
print("\nRATING AND SENTIMENT COMPARISON")

comparison = pd.crosstab(
    df["rating"],
    df["Sentiment"]
)

print(comparison)

# Step 8: Create sentiment graph
plt.figure(figsize=(8, 5))

sentiment_counts.plot(kind="bar")

plt.title("Beauty Customer Sentiment Analysis")
plt.xlabel("Sentiment")
plt.ylabel("Number of Reviews")

plt.xticks(rotation=0)
plt.tight_layout()

plt.savefig("data/sentiment_analysis.png")
plt.show()

# Step 9: Save results
df.to_csv(
    "data/sentiment_results.csv",
    index=False
)

print("\nSentiment analysis completed!")
print("Results saved successfully.")

print("\nEnd of the program")
