
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import nltk
from textblob import TextBlob

print("====================================")
print(" BEAUTY BRAND SENTIMENT ANALYSIS")
print("====================================")

print("All libraries imported successfully!")

# Sample customer reviews
reviews = [
    "This skincare cream is amazing",
    "Very bad product and poor quality",
    "I love this face wash",
    "The product is okay",
    "Very disappointing experience",
    "Excellent quality and good results"
]

# Create DataFrame
df = pd.DataFrame({"Review": reviews})

# Sentiment analysis
def analyze_sentiment(review):
    score = TextBlob(review).sentiment.polarity

    if score > 0:
        return "Positive"
    elif score < 0:
        return "Negative"
    else:
        return "Neutral"

df["Sentiment"] = df["Review"].apply(analyze_sentiment)

# Display results
print("\nCustomer Review Analysis:")
print(df)

print("\nSentiment Summary:")
print(df["Sentiment"].value_counts())

# Plot graph
df["Sentiment"].value_counts().plot(kind="bar")

plt.title("Beauty Product Sentiment Analysis")
plt.xlabel("Sentiment")
plt.ylabel("Number of Reviews")
plt.tight_layout()
plt.show()

print("\nEnd of the program")
