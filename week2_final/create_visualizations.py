
import os
import pandas as pd
import matplotlib.pyplot as plt

# --------------------------------
# CREATE OUTPUT FOLDER
# --------------------------------

os.makedirs("outputs/figures", exist_ok=True)

# --------------------------------
# LOAD DATASETS
# --------------------------------

df = pd.read_csv(
    "data/processed/sentiment_analysis.csv"
)

brands = pd.read_csv(
    "data/processed/reliable_brand_sentiment.csv"
)

print("TOTAL REVIEWS:", len(df))
print("TOTAL BRANDS:", len(brands))


# --------------------------------
# CHART 1: OVERALL SENTIMENT
# --------------------------------

sentiment_counts = df["sentiment"].value_counts()

plt.figure(figsize=(8, 6))

plt.pie(
    sentiment_counts,
    labels=sentiment_counts.index,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Overall Beauty Product Sentiment")

plt.savefig(
    "outputs/figures/overall_sentiment.png",
    bbox_inches="tight"
)

plt.show()


# --------------------------------
# CHART 2: TOP 10 POSITIVE BRANDS
# --------------------------------

top_brands = brands.sort_values(
    "Positive %",
    ascending=False
).head(10)

plt.figure(figsize=(10, 6))

plt.barh(
    top_brands["brand"],
    top_brands["Positive %"]
)

plt.xlabel("Positive Sentiment (%)")
plt.ylabel("Beauty Brands")

plt.title("Top 10 Beauty Brands by Positive Sentiment")

plt.gca().invert_yaxis()

plt.tight_layout()

plt.savefig(
    "outputs/figures/top_10_brands.png",
    bbox_inches="tight"
)

plt.show()


# --------------------------------
# CHART 3: TOP 10 NEGATIVE BRANDS
# --------------------------------

bottom_brands = brands.sort_values(
    "Negative %",
    ascending=False
).head(10)

plt.figure(figsize=(10, 6))

plt.barh(
    bottom_brands["brand"],
    bottom_brands["Negative %"]
)

plt.xlabel("Negative Sentiment (%)")
plt.ylabel("Beauty Brands")

plt.title("Top 10 Beauty Brands by Negative Sentiment")

plt.gca().invert_yaxis()

plt.tight_layout()

plt.savefig(
    "outputs/figures/negative_sentiment_brands.png",
    bbox_inches="tight"
)

plt.show()


# --------------------------------
# COMPLETION MESSAGE
# --------------------------------

print("\nALL CHARTS CREATED SUCCESSFULLY!")

print("\nCHART FILES:")
print("1. overall_sentiment.png")
print("2. top_10_brands.png")
print("3. negative_sentiment_brands.png")

print("\nCharts saved in outputs/figures/")

print("\nEnd of the program")
