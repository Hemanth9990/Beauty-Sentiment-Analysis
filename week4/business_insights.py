import pandas as pd

products = pd.read_csv("engineered_data/products_engineered.csv")
reviews = pd.read_csv("engineered_data/reviews_engineered.csv")

print("WEEK 4 - BUSINESS INSIGHTS")
print("=" * 40)

# Sentiment percentages
sentiment = reviews["sentiment"].value_counts(normalize=True) * 100
print("\nSENTIMENT PERCENTAGES:")
print(sentiment.round(2))

# Product price categories
print("\nPRICE CATEGORY PERCENTAGES:")
print((products["price_category"].value_counts(normalize=True) * 100).round(2))

# Average rating by price category
print("\nAVERAGE PRODUCT RATING BY PRICE CATEGORY:")
print(products.groupby("price_category", observed=True)["aggregate_rating"].mean().round(2))

# Brands with the most products
print("\nTOP 10 BRANDS BY PRODUCT COUNT:")
print(products["brand"].value_counts().head(10))

# Categories with the most products
print("\nTOP 10 PRODUCT CATEGORIES:")
print(products["category"].value_counts().head(10))

# Review activity by year
print("\nREVIEWS BY YEAR:")
print(reviews["review_year"].value_counts().sort_index())

print("\nBusiness insights analysis completed.")