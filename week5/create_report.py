from docx import Document
from docx.shared import Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

document = Document()

# Title
title = document.add_heading(
    "Week 5 - Predictive Modeling and Algorithm Selection", 0
)
title.alignment = WD_ALIGN_PARAGRAPH.CENTER

document.add_paragraph("Student Name: Hemanth Meesala")
document.add_paragraph("Project: Beauty Sentiment Analysis")
document.add_paragraph("Assignment: YuvaIntern - Week 5")

# Introduction
document.add_heading("1. Introduction", level=1)
document.add_paragraph(
    "This project focuses on analyzing customer reviews of beauty "
    "products and predicting customer sentiment using machine learning. "
    "Logistic Regression and Decision Tree classifiers are implemented "
    "and compared to identify the better-performing model."
)

# Business problem
document.add_heading("2. Business Problem", level=1)
document.add_paragraph(
    "Beauty brands receive large volumes of customer reviews. "
    "Manually analyzing these reviews is time-consuming. "
    "An automated sentiment classification system can help businesses "
    "understand customer satisfaction and identify product complaints."
)

# Objectives
document.add_heading("3. Project Objectives", level=1)
objectives = [
    "Predict positive, negative and neutral customer sentiments.",
    "Implement two machine learning algorithms.",
    "Compare model performance using evaluation metrics.",
    "Select the best-performing model.",
    "Generate useful business insights."
]

for item in objectives:
    document.add_paragraph(item, style="List Bullet")

# Dataset
document.add_heading("4. Dataset Description", level=1)
document.add_paragraph(
    "The original review dataset contains 40,324 customer reviews. "
    "The dataset includes review text, ratings, product information "
    "and publication dates. Sentiment labels are generated from "
    "customer ratings."
)

table = document.add_table(rows=1, cols=2)
table.style = "Table Grid"
table.rows[0].cells[0].text = "Rating"
table.rows[0].cells[1].text = "Sentiment"

for rating, sentiment in [
    ("4-5", "Positive"),
    ("3", "Neutral"),
    ("1-2", "Negative")
]:
    cells = table.add_row().cells
    cells[0].text = rating
    cells[1].text = sentiment

# Preprocessing
document.add_heading("5. Data Preprocessing", level=1)

steps = [
    "Load the review dataset using Pandas.",
    "Remove missing review text and ratings.",
    "Generate sentiment labels from ratings.",
    "Remove duplicate review texts.",
    "Split the dataset into 80% training and 20% testing.",
    "Convert text into numerical features using TF-IDF.",
    "Apply balanced class weights during model training."
]

for step in steps:
    document.add_paragraph(step, style="List Bullet")

# Algorithms
document.add_heading("6. Algorithm Selection", level=1)

document.add_heading("6.1 Logistic Regression", level=2)
document.add_paragraph(
    "Logistic Regression is a supervised machine learning algorithm "
    "used for classification. It learns relationships between text "
    "features and sentiment categories."
)
document.add_paragraph(
    "Advantages: Efficient for sparse text data, relatively fast "
    "and suitable for sentiment classification."
)
document.add_paragraph(
    "Limitation: It may struggle with complex nonlinear relationships."
)

document.add_heading("6.2 Decision Tree", level=2)
document.add_paragraph(
    "A Decision Tree classifies data by repeatedly splitting "
    "features into branches based on learned conditions."
)
document.add_paragraph(
    "Advantages: Easy to interpret and capable of learning "
    "nonlinear relationships."
)
document.add_paragraph(
    "Limitations: Can overfit and may perform poorly with "
    "high-dimensional text features."
)

# Evaluation
document.add_heading("7. Model Evaluation", level=1)
document.add_paragraph(
    "Both models were evaluated on 3,751 testing reviews using "
    "accuracy, precision, recall and F1-score."
)

table = document.add_table(rows=1, cols=3)
table.style = "Table Grid"

headers = ["Metric", "Logistic Regression", "Decision Tree"]
for i, header in enumerate(headers):
    table.rows[0].cells[i].text = header

results = [
    ("Accuracy", "79.87%", "65.10%"),
    ("Macro Precision", "64%", "50%"),
    ("Macro Recall", "69%", "54%"),
    ("Macro F1-score", "66%", "51%"),
    ("Weighted F1-score", "82%", "67%")
]

for result in results:
    cells = table.add_row().cells
    for i, value in enumerate(result):
        cells[i].text = value

# Class results
document.add_heading("8. Sentiment Classification Results", level=1)

table = document.add_table(rows=1, cols=4)
table.style = "Table Grid"

headers = ["Sentiment", "LR F1-score", "DT F1-score", "Test Reviews"]
for i, header in enumerate(headers):
    table.rows[0].cells[i].text = header

class_results = [
    ("Negative", "0.75", "0.56", "840"),
    ("Neutral", "0.33", "0.19", "304"),
    ("Positive", "0.89", "0.76", "2607")
]

for result in class_results:
    cells = table.add_row().cells
    for i, value in enumerate(result):
        cells[i].text = value

# Overfitting
document.add_heading("9. Overfitting and Underfitting", level=1)
document.add_paragraph(
    "Overfitting occurs when a model learns training data too closely. "
    "Underfitting occurs when a model fails to learn important patterns. "
    "The Decision Tree depth was limited to 30 to control complexity. "
    "Future improvements can include cross-validation and "
    "hyperparameter tuning. Training scores were not recorded, "
    "so overfitting cannot be confirmed from test results alone."
)

# Business insights
document.add_heading("10. Business Insights", level=1)
insights = [
    "Identify negative customer feedback automatically.",
    "Monitor customer satisfaction with beauty products.",
    "Support product quality improvements.",
    "Reduce manual review analysis.",
    "Improve customer feedback monitoring."
]

for insight in insights:
    document.add_paragraph(insight, style="List Bullet")

# Best model
document.add_heading("11. Best Model Selection", level=1)
document.add_paragraph(
    "Logistic Regression was selected as the best model because "
    "it achieved 79.87% accuracy compared with 65.10% for the "
    "Decision Tree. It also achieved higher macro precision, "
    "macro recall and macro F1-score. However, neutral sentiment "
    "classification remains a limitation."
)

# Future improvements
document.add_heading("12. Future Improvements", level=1)

improvements = [
    "Improve neutral sentiment classification.",
    "Perform cross-validation.",
    "Tune model hyperparameters.",
    "Compare additional algorithms such as Naive Bayes and SVM.",
    "Deploy the selected model through a web application."
]

for item in improvements:
    document.add_paragraph(item, style="List Bullet")

# Conclusion
document.add_heading("13. Conclusion", level=1)
document.add_paragraph(
    "The Week 5 assignment successfully implemented and evaluated "
    "two machine learning models for beauty product sentiment analysis. "
    "Logistic Regression demonstrated better performance on the "
    "testing dataset and was selected for further development."
)

# Save report
document.save("Week5_Report.docx")

print("Week 5 Report generated successfully!")