import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load normalized dataset
products = pd.read_csv("outputs/products_normalized.csv")

# Set visualization style
sns.set_theme(style="whitegrid")

# 1. Price Distribution
plt.figure(figsize=(10, 6))
sns.histplot(products["price"], bins=30, kde=True)
plt.title("Product Price Distribution")
plt.xlabel("Price")
plt.ylabel("Frequency")
plt.savefig("outputs/price_distribution.png")
plt.close()

# 2. Top 10 Brands
plt.figure(figsize=(10, 6))
top_brands = products["brand"].value_counts().head(10)
sns.barplot(x=top_brands.values, y=top_brands.index)
plt.title("Top 10 Brands by Product Count")
plt.xlabel("Number of Products")
plt.ylabel("Brand")
plt.tight_layout()
plt.savefig("outputs/top_brands.png")
plt.close()

# 3. Rating Distribution
plt.figure(figsize=(10, 6))
sns.histplot(products["aggregate_rating"], bins=20)
plt.title("Product Rating Distribution")
plt.xlabel("Rating")
plt.ylabel("Frequency")
plt.savefig("outputs/rating_distribution.png")
plt.close()

# 4. Correlation Heatmap
plt.figure(figsize=(8, 6))
columns = ["price", "review_count", "aggregate_rating"]
correlation = products[columns].corr()

sns.heatmap(correlation, annot=True, cmap="coolwarm")
plt.title("Correlation Heatmap")
plt.savefig("outputs/correlation_heatmap.png")
plt.close()

print("ALL VISUALIZATIONS GENERATED SUCCESSFULLY")