
import pandas as pd
import re

print("====================================")
print(" IMPROVED CUSTOMER COMPLAINT ANALYSIS")
print("====================================")

# Step 1: Load sentiment dataset
df = pd.read_csv("data/sentiment_results.csv")

# Step 2: Select negative reviews
negative_reviews = df[
    df["Sentiment"] == "Negative"
].copy()

print("\nTotal negative reviews:",
      len(negative_reviews))

# Step 3: Define complaint keywords
complaints = {

    "Skin Irritation": [
        "irritation", "irritated", "burning",
        "itching", "rash", "redness"
    ],

    "Dryness": [
        "dry", "drying", "dried", "flaky"
    ],

    "Oily Skin": [
        "oily", "oil", "greasy"
    ],

    "Product Effectiveness": [
        "not working", "doesn't work",
        "didn't work", "not effective",
        "no results", "no effect",
        "waste of money"
    ],

    "Packaging": [
        "broken", "leaking", "packaging",
        "damaged"
    ],

    "Price": [
        "expensive", "price", "costly",
        "overpriced"
    ]
}

# Step 4: Count unique matching reviews
results = {}

for category, keywords in complaints.items():

    pattern = "|".join(
        re.escape(word) for word in keywords
    )

    matches = negative_reviews[
        "review_text"
    ].str.contains(
        pattern,
        case=False,
        na=False,
        regex=True
    )

    results[category] = int(matches.sum())

# Step 5: Display results
print("\nCOMPLAINT CATEGORY RESULTS")

for category, count in results.items():

    print(category, ":", count)

# Step 6: Sort categories
complaint_series = pd.Series(
    results
).sort_values(ascending=False)

print("\nRANKED CUSTOMER COMPLAINTS")

print(complaint_series)

# Step 7: Save report
complaint_series.to_csv(
    "data/complaint_report.csv"
)

# Step 8: Display graph
import matplotlib.pyplot as plt

plt.figure(figsize=(10, 5))

complaint_series.plot(kind="bar")

plt.title("Beauty Customer Complaint Analysis")
plt.xlabel("Complaint Category")
plt.ylabel("Number of Negative Reviews")

plt.xticks(rotation=30)
plt.tight_layout()

plt.savefig("data/complaint_analysis.png")
plt.show()

print("\nImproved complaint analysis completed!")
print("Report and graph saved successfully.")

print("\nEnd of the program")
