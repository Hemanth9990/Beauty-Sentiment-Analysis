
import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Create output folder
os.makedirs("outputs/figures", exist_ok=True)

# Load dataset
df = pd.read_csv(
    "data/processed/text_sentiment_analysis.csv"
)

# Sentiment order
categories = ["Positive", "Negative", "Neutral"]

# Calculate percentages
rating_pct = (
    df["sentiment"].value_counts(normalize=True)
    .reindex(categories, fill_value=0) * 100
)

nlp_pct = (
    df["text_sentiment"].value_counts(normalize=True)
    .reindex(categories, fill_value=0) * 100
)

# --------------------------------
# CHART 1: Rating vs NLP
# --------------------------------

comparison = pd.DataFrame({
    "Rating Based": rating_pct,
    "NLP Based": nlp_pct
})

comparison.plot(kind="bar", figsize=(9, 6))

plt.title("Rating vs NLP Sentiment")
plt.xlabel("Sentiment")
plt.ylabel("Percentage (%)")
plt.xticks(rotation=0)
plt.tight_layout()

plt.savefig(
    "outputs/figures/rating_vs_nlp.png",
    bbox_inches="tight"
)

plt.show()

# --------------------------------
# CHART 2: Agreement
# --------------------------------

matched = (
    df["sentiment"] == df["text_sentiment"]
).sum()

different = len(df) - matched

plt.figure(figsize=(8, 6))

plt.pie(
    [matched, different],
    labels=["Matching", "Different"],
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Sentiment Agreement")

plt.savefig(
    "outputs/figures/sentiment_agreement.png",
    bbox_inches="tight"
)

plt.show()

# --------------------------------
# CHART 3: Heatmap
# --------------------------------

matrix = pd.crosstab(
    df["sentiment"],
    df["text_sentiment"]
)

plt.figure(figsize=(8, 6))

sns.heatmap(
    matrix,
    annot=True,
    fmt="d",
    cmap="Blues"
)

plt.title("Sentiment Comparison Heatmap")
plt.xlabel("NLP Sentiment")
plt.ylabel("Rating Sentiment")
plt.tight_layout()

plt.savefig(
    "outputs/figures/sentiment_heatmap.png",
    bbox_inches="tight"
)

plt.show()

print("\nAll comparison charts created!")
print("Charts saved in outputs/figures/")
print("\nEnd of the program")
