import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score, classification_report

# Load the review dataset
df = pd.read_csv("../data/review_data.csv")

# Remove missing review text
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

# Remove duplicate review texts to reduce data leakage
df = df.drop_duplicates(subset=["text"])

# Input and output
X = df["text"]
y = df["sentiment"]

# Split dataset into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# Convert text into numerical features
vectorizer = TfidfVectorizer(
    max_features=5000,
    stop_words="english"
)

X_train_vec = vectorizer.fit_transform(X_train)
X_test_vec = vectorizer.transform(X_test)

# Model 1: Logistic Regression
model1 = LogisticRegression(
    max_iter=1000,
    class_weight="balanced"
)

model1.fit(X_train_vec, y_train)
pred1 = model1.predict(X_test_vec)

print("\nLOGISTIC REGRESSION RESULTS")
print("Accuracy:", accuracy_score(y_test, pred1))
print(classification_report(y_test, pred1))

# Model 2: Decision Tree
model2 = DecisionTreeClassifier(
    max_depth=30,
    class_weight="balanced",
    random_state=42
)

model2.fit(X_train_vec, y_train)
pred2 = model2.predict(X_test_vec)

print("\nDECISION TREE RESULTS")
print("Accuracy:", accuracy_score(y_test, pred2))
print(classification_report(y_test, pred2))

# Compare both models
print("\nMODEL COMPARISON")
print("Logistic Regression:", accuracy_score(y_test, pred1))
print("Decision Tree:", accuracy_score(y_test, pred2))