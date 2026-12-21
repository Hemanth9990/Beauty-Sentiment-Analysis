import pandas as pd
from sklearn.preprocessing import MinMaxScaler

# Load cleaned dataset
products = pd.read_csv("outputs/products_cleaned.csv")

# Select numerical columns
columns = ["price", "review_count", "aggregate_rating"]

# Create scaler
scaler = MinMaxScaler()

# Normalize numerical columns
normalized = scaler.fit_transform(products[columns])

# Add normalized columns
for i, column in enumerate(columns):
    products[column + "_normalized"] = normalized[:, i]

# Save normalized dataset
products.to_csv("outputs/products_normalized.csv", index=False)

# Display results
print("NORMALIZED DATA:")
print(products[[c + "_normalized" for c in columns]].head())

print("\nNORMALIZATION COMPLETED SUCCESSFULLY")