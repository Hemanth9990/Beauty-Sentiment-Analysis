
import pandas as pd

print("====================================")
print(" BEAUTY DATASET INSPECTION")
print("====================================")

# Load real customer reviews
df = pd.read_csv("data/reviews.csv")

# Display first five records
print("\nFIRST FIVE RECORDS")
print(df.head())

# Display number of rows and columns
print("\nDATASET SHAPE")
print(df.shape)

# Display all column names
print("\nDATASET COLUMNS")
print(df.columns.tolist())

# Display dataset information
print("\nDATASET INFORMATION")
df.info()

# Display missing values
print("\nMISSING VALUES")
print(df.isnull().sum())

print("\nEnd of the program")
