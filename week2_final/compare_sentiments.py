
import pandas as pd

# Load NLP sentiment dataset
df = pd.read_csv(
    "data/processed/text_sentiment_analysis.csv"
)

print("TOTAL REVIEWS:", len(df))

# Compare rating and text sentiment
df["sentiment_match"] = (
    df["sentiment"] == df["text_sentiment"]
)

# Count matching and different results
matched = df["sentiment_match"].sum()
different = len(df) - matched

# Calculate agreement percentage
agreement = (matched / len(df)) * 100

print("\nSENTIMENT COMPARISON:")
print("Matching Results:", matched)
print("Different Results:", different)

print("\nAGREEMENT PERCENTAGE:")
print(round(agreement, 2), "%")

# Create comparison table
comparison = pd.crosstab(
    df["sentiment"],
    df["text_sentiment"]
)

print("\nCOMPARISON TABLE:")
print(comparison)

# Save comparison results
comparison.to_csv(
    "data/processed/sentiment_comparison.csv"
)

print("\nComparison completed successfully!")
print("End of the program")
