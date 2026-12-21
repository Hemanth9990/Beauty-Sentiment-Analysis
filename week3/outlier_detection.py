import pandas as pd

# Load cleaned product dataset
products = pd.read_csv("outputs/products_cleaned.csv")

# Select numerical columns
columns = ["price", "review_count", "aggregate_rating"]

print("OUTLIER DETECTION USING IQR METHOD")

for column in columns:

    Q1 = products[column].quantile(0.25)
    Q3 = products[column].quantile(0.75)

    IQR = Q3 - Q1

    lower = Q1 - 1.5 * IQR
    upper = Q3 + 1.5 * IQR

    outliers = products[
        (products[column] < lower) |
        (products[column] > upper)
    ]

    print("\nColumn:", column)
    print("Lower Bound:", lower)
    print("Upper Bound:", upper)
    print("Outlier Count:", len(outliers))

print("\nOUTLIER DETECTION COMPLETED")