import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Load cleaned datasets
products = pd.read_csv("../week3/outputs/products_cleaned.csv")
reviews = pd.read_csv("../week3/outputs/reviews_cleaned.csv")

# Create visualization folder
os.makedirs("visualizations", exist_ok=True)

print("EXPLORATORY DATA ANALYSIS")
print("=" * 40)

# Dataset summary
print("\nTotal Products:", len(products))
print("Total Reviews:", len(reviews))
print("Total Brands:", products["brand"].nunique())
print("Total Categories:", products["category"].nunique())

# Statistical analysis
print("\nPRODUCT PRICE STATISTICS:")
print(products["price"].describe())

print("\nREVIEW RATING STATISTICS:")
print(reviews["rating_value"].describe())

# Top 10 brands
print("\nTOP 10 BRANDS:")
print(products["brand"].value_counts().head(10))

# Top 10 categories
print("\nTOP 10 CATEGORIES:")
print(products["category"].value_counts().head(10))

# Average review rating
print("\nAverage Review Rating:",
      round(reviews["rating_value"].mean(), 2))

# Visualization settings
sns.set_theme(style="whitegrid")

# Graph 1: Top 10 brands
plt.figure(figsize=(12, 6))
products["brand"].value_counts().head(10).plot(
    kind="bar", color="skyblue"
)
plt.title("Top 10 Brands by Product Count")
plt.xlabel("Brand")
plt.ylabel("Number of Products")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig("visualizations/top_10_brands.png")
plt.close()

# Graph 2: Top 10 categories
plt.figure(figsize=(12, 6))
products["category"].value_counts().head(10).plot(
    kind="bar", color="orange"
)
plt.title("Top 10 Product Categories")
plt.xlabel("Category")
plt.ylabel("Number of Products")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig("visualizations/top_10_categories.png")
plt.close()

# Graph 3: Product price distribution
plt.figure(figsize=(10, 6))
sns.histplot(products["price"], bins=30, kde=True)
plt.title("Product Price Distribution")
plt.xlabel("Price")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig("visualizations/price_distribution.png")
plt.close()

# Graph 4: Customer rating distribution
plt.figure(figsize=(10, 6))
sns.countplot(data=reviews, x="rating_value")
plt.title("Customer Rating Distribution")
plt.xlabel("Rating")
plt.ylabel("Number of Reviews")
plt.tight_layout()
plt.savefig("visualizations/rating_distribution.png")
plt.close()

# Graph 5: Product correlation heatmap
numeric_data = products[
    ["price", "review_count", "aggregate_rating"]
]

plt.figure(figsize=(8, 6))
sns.heatmap(numeric_data.corr(), annot=True,
            cmap="coolwarm", fmt=".2f")
plt.title("Product Correlation Heatmap")
plt.tight_layout()
plt.savefig("visualizations/correlation_heatmap.png")
plt.close()

print("\nEDA completed successfully.")
print("All graphs saved in visualizations folder.")