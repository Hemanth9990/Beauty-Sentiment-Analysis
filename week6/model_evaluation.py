import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score,
    f1_score, classification_report, confusion_matrix,
    ConfusionMatrixDisplay
)

# Load dataset
df = pd.read_csv("../data/review_data.csv")

# Remove missing values
df = df.dropna(subset=["text", "rating_value"])

# Create sentiment labels
def get_sentiment(rating):
    if rating >= 4:
        return "Positive"
    elif rating == 3:
        return "Neutral"
    else:
        return "Negative"

df["sentiment"] = df["rating_value"].apply(get_sentiment)

# Remove duplicate review texts
df = df.drop_duplicates(subset=["text"])

# Input and output
X = df["text"]
y = df["sentiment"]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# TF-IDF vectorization
vectorizer = TfidfVectorizer(
    max_features=5000, stop_words="english"
)

X_train_vec = vectorizer.fit_transform(X_train)
X_test_vec = vectorizer.transform(X_test)

# Train Logistic Regression
model1 = LogisticRegression(
    max_iter=1000, class_weight="balanced"
)
model1.fit(X_train_vec, y_train)
pred1 = model1.predict(X_test_vec)

# Train Decision Tree
model2 = DecisionTreeClassifier(
    max_depth=30, class_weight="balanced",
    random_state=42
)
model2.fit(X_train_vec, y_train)
pred2 = model2.predict(X_test_vec)

# Evaluate models
results = []

for name, prediction in [
    ("Logistic Regression", pred1),
    ("Decision Tree", pred2)
]:
    accuracy = accuracy_score(y_test, prediction)
    precision = precision_score(
        y_test, prediction, average="macro"
    )
    recall = recall_score(
        y_test, prediction, average="macro"
    )
    f1 = f1_score(y_test, prediction, average="macro")

    results.append([name, accuracy, precision, recall, f1])

    print("\n", name.upper(), "RESULTS")
    print("Accuracy:", round(accuracy * 100, 2), "%")
    print(classification_report(y_test, prediction))

# Save performance metrics
metrics = pd.DataFrame(
    results,
    columns=["Model", "Accuracy", "Precision",
             "Recall", "F1 Score"]
)

metrics.to_csv("performance_metrics.csv", index=False)

# Model comparison graph
metrics.set_index("Model").plot(
    kind="bar", figsize=(10, 6)
)
plt.title("Model Performance Comparison")
plt.ylabel("Score")
plt.ylim(0, 1)
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("model_comparison.png")
plt.close()

# Confusion matrix for Logistic Regression
labels = ["Negative", "Neutral", "Positive"]

cm = confusion_matrix(y_test, pred1, labels=labels)

display = ConfusionMatrixDisplay(
    confusion_matrix=cm,
    display_labels=labels
)

display.plot()
plt.title("Logistic Regression Confusion Matrix")
plt.tight_layout()
plt.savefig("confusion_matrix.png")
plt.close()

print("\nWeek 6 model evaluation completed!")