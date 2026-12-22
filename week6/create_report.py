import pandas as pd
from docx import Document
from docx.shared import Inches, Pt

# Create Word document
doc = Document()

doc.add_heading("Week 6 – Model Evaluation Report", 0)
doc.add_heading("Beauty & Wellness Brand Sentiment Analysis", 1)

doc.add_paragraph("Internship: YuvaIntern")
doc.add_paragraph("Week 6: Model Evaluation, Reporting & Business Impact Communication")

# Executive Summary
doc.add_heading("1. Executive Summary", level=1)

doc.add_paragraph(
    "This report evaluates Logistic Regression and Decision Tree "
    "models for classifying beauty and wellness customer reviews "
    "into positive, neutral and negative sentiments. Logistic "
    "Regression achieved 79.87% accuracy and outperformed the "
    "Decision Tree model, which achieved 65.10% accuracy."
)

# Objectives
doc.add_heading("2. Project Objectives", level=1)

objectives = [
    "Evaluate predictive model performance.",
    "Compare classification algorithms.",
    "Identify the best-performing model.",
    "Understand customer sentiment patterns.",
    "Provide actionable business recommendations."
]

for item in objectives:
    doc.add_paragraph(item, style="List Bullet")

# Dataset
doc.add_heading("3. Dataset and Methodology", level=1)

doc.add_paragraph(
    "The review dataset contains customer review text and ratings. "
    "Missing review text and ratings were removed, followed by "
    "duplicate review texts. Sentiment labels were generated "
    "from customer ratings."
)

doc.add_paragraph("Ratings 4–5: Positive")
doc.add_paragraph("Rating 3: Neutral")
doc.add_paragraph("Ratings 1–2: Negative")

doc.add_paragraph(
    "The dataset was divided into 80% training and 20% testing "
    "using stratified sampling. TF-IDF converted review text "
    "into numerical features. The vectorizer was fitted only "
    "on the training data."
)

# Performance metrics
doc.add_heading("4. Model Performance Comparison", level=1)

metrics = pd.read_csv("performance_metrics.csv")

table = doc.add_table(rows=1, cols=5)
table.style = "Table Grid"

headers = ["Model", "Accuracy", "Precision", "Recall", "F1 Score"]

for i, header in enumerate(headers):
    table.rows[0].cells[i].text = header

for _, row in metrics.iterrows():
    cells = table.add_row().cells
    cells[0].text = str(row["Model"])
    cells[1].text = f'{row["Accuracy"] * 100:.2f}%'
    cells[2].text = f'{row["Precision"] * 100:.2f}%'
    cells[3].text = f'{row["Recall"] * 100:.2f}%'
    cells[4].text = f'{row["F1 Score"] * 100:.2f}%'

doc.add_paragraph(
    "Precision, recall and F1-score in this table use macro "
    "averaging, giving equal importance to each sentiment class."
)

# Visualizations
doc.add_heading("5. Model Performance Visualization", level=1)

doc.add_picture("model_comparison.png", width=Inches(6))

doc.add_paragraph(
    "Logistic Regression achieved higher accuracy and macro "
    "F1-score than the Decision Tree model."
)

doc.add_heading("6. Confusion Matrix", level=1)

doc.add_picture("confusion_matrix.png", width=Inches(5.5))

doc.add_paragraph(
    "The confusion matrix shows the actual and predicted "
    "sentiment classes for Logistic Regression. Diagonal "
    "values represent correct predictions."
)

# Evaluation
doc.add_heading("7. Evaluation Metrics", level=1)

doc.add_paragraph(
    "Accuracy: The proportion of correctly classified reviews."
)

doc.add_paragraph(
    "Precision: The proportion of predictions for a class "
    "that are correct."
)

doc.add_paragraph(
    "Recall: The proportion of actual examples of a class "
    "that the model identifies."
)

doc.add_paragraph(
    "F1-score: The harmonic mean of precision and recall."
)

# Validation
doc.add_heading("8. Validation Strategy", level=1)

doc.add_paragraph(
    "The current evaluation uses a stratified 80:20 train-test "
    "split with random state 42. Duplicate review texts were "
    "removed before splitting."
)

doc.add_paragraph(
    "Future validation should include stratified cross-validation "
    "on training data, hyperparameter tuning, and evaluation "
    "on an independent or time-based test dataset."
)

doc.add_paragraph(
    "Multiclass AUC-ROC can be evaluated in future work using "
    "predicted class probabilities. It was not measured in "
    "the current evaluation."
)

# Business impact
doc.add_heading("9. Business Impact", level=1)

doc.add_paragraph(
    "Sentiment classification can help beauty brands monitor "
    "customer satisfaction, identify negative feedback, "
    "improve products and support marketing decisions."
)

# Recommendations
doc.add_heading("10. Business Recommendations", level=1)

recommendations = [
    "Monitor negative customer reviews regularly.",
    "Investigate recurring product complaints.",
    "Use positive feedback to identify product strengths.",
    "Improve neutral sentiment detection before automation.",
    "Review uncertain predictions manually.",
    "Track sentiment trends across brands and categories."
]

for item in recommendations:
    doc.add_paragraph(item, style="List Bullet")

# Limitations
doc.add_heading("11. Limitations and Future Improvements", level=1)

doc.add_paragraph(
    "Neutral sentiment has relatively low precision and recall. "
    "The dataset is imbalanced, and sentiment labels are "
    "derived from ratings rather than manually annotated text. "
    "Ratings may not always match the review language."
)

doc.add_paragraph(
    "Future work can include improved text preprocessing, "
    "additional models, cross-validation and probability-based "
    "evaluation."
)

# Conclusion
doc.add_heading("12. Conclusion", level=1)

doc.add_paragraph(
    "Logistic Regression is the preferred model among the "
    "two evaluated models. It achieved 79.87% accuracy on "
    "3,751 test reviews. The results support its use as a "
    "starting point for customer sentiment analysis, with "
    "further improvements needed for neutral sentiment."
)

# Save report
doc.save("Week6_Report.docx")

print("Week 6 Report generated successfully!")