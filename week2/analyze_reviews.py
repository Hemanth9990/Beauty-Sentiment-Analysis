"""Beginner-friendly EDA for beauty product reviews.
Input: data/raw/reviews.csv (place this file in the repository root)
Run: python week2/analyze_reviews.py
"""
from pathlib import Path
import re
import sys
import pandas as pd
import matplotlib.pyplot as plt
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT / "data" / "raw" / "reviews.csv"
PROCESSED = ROOT / "data" / "processed"
OUTPUT = ROOT / "outputs"
FIGURES = OUTPUT / "figures"

TEXT_COLUMNS = ["review_text", "review", "text", "content", "body", "review content"]
RATING_COLUMNS = ["rating", "ratings", "stars", "star_rating", "score"]
PRODUCT_COLUMNS = ["product_name", "product", "product_title", "product_id"]
BRAND_COLUMNS = ["brand", "brand_name"]
DATE_COLUMNS = ["review_date", "date", "created_at", "submission_time"]


def find_column(df, candidates):
    lookup = {str(c).strip().lower(): c for c in df.columns}
    return next((lookup[c.lower()] for c in candidates if c.lower() in lookup), None)


def clean_text(value):
    value = str(value)
    value = re.sub(r"<[^>]+>", " ", value)
    value = re.sub(r"https?://\S+|www\.\S+", " ", value)
    return re.sub(r"\s+", " ", value).strip()


def sentiment_label(score):
    if score >= 0.05:
        return "Positive"
    if score <= -0.05:
        return "Negative"
    return "Neutral"


def save_chart(series, title, xlabel, ylabel, path):
    ax = series.plot(kind="bar", figsize=(8, 5), edgecolor="black")
    ax.set_title(title)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    plt.xticks(rotation=0)
    plt.tight_layout()
    plt.savefig(path, dpi=160)
    plt.close()


def main():
    if not INPUT.exists():
        print(f"Dataset not found: {INPUT}")
        print("Download a permitted CSV and save it as data/raw/reviews.csv.")
        sys.exit(1)

    PROCESSED.mkdir(parents=True, exist_ok=True)
    FIGURES.mkdir(parents=True, exist_ok=True)
    OUTPUT.mkdir(parents=True, exist_ok=True)

    df = pd.read_csv(INPUT)
    print("Dataset shape:", df.shape)
    print("Columns:", list(df.columns))

    text_col = find_column(df, TEXT_COLUMNS)
    rating_col = find_column(df, RATING_COLUMNS)
    product_col = find_column(df, PRODUCT_COLUMNS)
    brand_col = find_column(df, BRAND_COLUMNS)
    date_col = find_column(df, DATE_COLUMNS)

    if text_col is None:
        raise ValueError("Review text column not found. Edit TEXT_COLUMNS in this script.")

    df["cleaned_review"] = df[text_col].fillna("").apply(clean_text)
    df = df[df["cleaned_review"].str.len() > 0].copy()
    before = len(df)
    df = df.drop_duplicates(subset=["cleaned_review"])
    duplicates_removed = before - len(df)

    df["rating_numeric"] = pd.to_numeric(df[rating_col], errors="coerce") if rating_col else pd.NA
    if date_col:
        df["review_date_parsed"] = pd.to_datetime(df[date_col], errors="coerce")

    analyzer = SentimentIntensityAnalyzer()
    df["sentiment_score"] = df["cleaned_review"].apply(
        lambda text: analyzer.polarity_scores(text)["compound"]
    )
    df["sentiment"] = df["sentiment_score"].apply(sentiment_label)
    df["word_count"] = df["cleaned_review"].apply(lambda text: len(text.split()))

    df.to_csv(PROCESSED / "cleaned_reviews.csv", index=False)

    lines = [
        "BEAUTY PRODUCT REVIEW — WEEK 2 EDA",
        f"Rows after basic cleaning: {len(df)}",
        f"Exact duplicate review texts removed: {duplicates_removed}",
        f"Review text column: {text_col}",
        f"Rating column: {rating_col}",
        f"Product column: {product_col}",
        f"Brand column: {brand_col}",
        f"Date column: {date_col}",
        "",
        "Missing values in source columns:",
        df[list(pd.read_csv(INPUT, nrows=0).columns)].isna().sum().to_string(),
        "",
        "Sentiment counts:",
        df["sentiment"].value_counts().to_string(),
        "",
        "Sentiment percentages:",
        df["sentiment"].value_counts(normalize=True).mul(100).round(2).to_string(),
        "",
        "Rating statistics:",
        df["rating_numeric"].describe().to_string(),
    ]

    sentiment_counts = df["sentiment"].value_counts().reindex(
        ["Positive", "Neutral", "Negative"], fill_value=0
    )
    save_chart(sentiment_counts, "Review Sentiment Distribution", "Sentiment",
               "Number of reviews", FIGURES / "sentiment_distribution.png")

    if df["rating_numeric"].notna().any():
        rating_counts = df["rating_numeric"].dropna().value_counts().sort_index()
        save_chart(rating_counts, "Star Rating Distribution", "Rating",
                   "Number of reviews", FIGURES / "rating_distribution.png")
        valid = df.dropna(subset=["rating_numeric"]).copy()
        valid["rating_group"] = valid["rating_numeric"].apply(
            lambda x: "Low (1-2)" if x <= 2 else ("Middle (3)" if x == 3 else "High (4-5)")
        )
        cross_tab = pd.crosstab(valid["rating_group"], valid["sentiment"])
        cross_tab.to_csv(OUTPUT / "week2_rating_sentiment_crosstab.csv")
        lines += ["", "Rating group vs text sentiment:", cross_tab.to_string()]

    (OUTPUT / "week2_summary.txt").write_text("\n".join(lines), encoding="utf-8")
    print("Finished. Check outputs/week2_summary.txt and outputs/figures/.")


if __name__ == "__main__":
    main()
