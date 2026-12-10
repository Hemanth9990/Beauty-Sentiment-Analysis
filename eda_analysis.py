
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

print("===================================")
print(" BEAUTY CUSTOMER DATA ANALYSIS")
print("===================================")

# Load cleaned dataset
df = pd.read_csv("data/cleaned_reviews.csv")

# 1. Dataset overview
print("\nDATASET OVERVIEW")
print("Total reviews:", len(df))
print("Total brands:", df["brandName"].nunique())
print("Total products:", df["displayName"].nunique())

# 2. Average rating
print("\nAVERAGE CUSTOMER RATING")
print(df["rating"].mean())

# 3. Rating distribution
print("\nRATING DISTRIBUTION")
print(df["rating"].value_counts().sort_index())

# 4. Most reviewed products
print("\nTOP 10 REVIEWED PRODUCTS")

top_products = df["displayName"].value_counts().head(10)

print(top_products)

# 5. Brand-wise average rating
print("\nBRAND-WISE RATINGS")

brand_ratings = (
    df.groupby("brandName")["rating"]
    .agg(["mean", "count"])
    .sort_values("count", ascending=False)
    .head(10)
)

print(brand_ratings)

# 6. Rating distribution graph
plt.figure(figsize=(8, 5))

sns.countplot(
    data=df,
    x="rating",
    order=[1, 2, 3, 4, 5]
)

plt.title("Customer Rating Distribution")
plt.xlabel("Star Rating")
plt.ylabel("Number of Reviews")

plt.tight_layout()
plt.savefig("data/rating_distribution.png")
plt.show()

# 7. Top products graph
plt.figure(figsize=(10, 6))

top_products.plot(kind="bar")

plt.title("Top 10 Most Reviewed Beauty Products")
plt.xlabel("Product")
plt.ylabel("Number of Reviews")
plt.xticks(rotation=60, ha="right")

plt.tight_layout()
plt.savefig("data/top_products.png")
plt.show()

print("\nEDA completed successfully!")
print("End of the program")
