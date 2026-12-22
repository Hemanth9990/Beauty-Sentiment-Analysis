from docx import Document
from docx.shared import Inches
import os

doc = Document()

doc.add_heading("YuvaIntern - Week 4 Report", 0)
doc.add_heading(
    "Beauty and Wellness Sentiment Analysis", level=1
)

doc.add_paragraph(
    "Topic: Exploratory Data Analysis and Feature Engineering"
)

doc.add_heading("1. Introduction", level=1)
doc.add_paragraph(
    "This project focuses on analyzing beauty and wellness "
    "product data and customer reviews to understand "
    "sentiment, product categories and pricing patterns."
)

doc.add_heading("2. Objectives", level=1)
doc.add_paragraph(
    "Perform exploratory data analysis, generate visualizations, "
    "create new features and identify business insights."
)

doc.add_heading("3. Tools and Technologies", level=1)
doc.add_paragraph(
    "Python, Pandas, Matplotlib, Seaborn and GitHub."
)

doc.add_heading("4. Dataset Summary", level=1)

table = doc.add_table(rows=1, cols=2)
table.style = "Table Grid"
table.rows[0].cells[0].text = "Metric"
table.rows[0].cells[1].text = "Value"

data = [
    ("Products", "4,256"),
    ("Reviews", "40,294"),
    ("Brands", "171"),
    ("Categories", "85"),
    ("Average price", "53.68"),
    ("Average review rating", "3.90")
]

for metric, value in data:
    cells = table.add_row().cells
    cells[0].text = metric
    cells[1].text = value

doc.add_heading("5. Exploratory Data Analysis", level=1)
doc.add_paragraph(
    "The analysis identified Caudalie as the brand with "
    "the most product records (165). Face serum was the "
    "largest category with 608 product records."
)

doc.add_heading("6. Data Visualizations", level=1)

graphs = [
    ("top_10_brands.png", "Top 10 Brands"),
    ("top_10_categories.png", "Top 10 Categories"),
    ("price_distribution.png", "Price Distribution"),
    ("rating_distribution.png", "Rating Distribution"),
    ("correlation_heatmap.png", "Correlation Heatmap")
]

for filename, title in graphs:
    path = os.path.join("visualizations", filename)
    if os.path.exists(path):
        doc.add_heading(title, level=2)
        doc.add_picture(path, width=Inches(5.5))

doc.add_heading("7. Feature Engineering", level=1)
doc.add_paragraph(
    "New features were created: price_category, "
    "rating_category, sentiment, review_year and review_month. "
    "Sentiment was assigned using review ratings."
)

doc.add_heading("8. Sentiment Analysis Results", level=1)
doc.add_paragraph(
    "Positive: 27,979 (69.44%)\n"
    "Negative: 9,016 (22.38%)\n"
    "Neutral: 3,299 (8.19%)"
)

doc.add_heading("9. Business Insights", level=1)
doc.add_paragraph(
    "Mid-range products represent 40.16% of products. "
    "Budget products represent 36.00%, while premium "
    "products represent 23.85%."
)

doc.add_paragraph(
    "Average product ratings were 4.26 for budget, "
    "4.41 for mid-range and 4.43 for premium products."
)

doc.add_paragraph(
    "Most reviews were positive. Negative reviews could "
    "be examined further to identify customer complaints."
)

doc.add_paragraph(
    "The dataset contains 31,607 reviews from 2025. "
    "This reflects dataset coverage and does not by itself "
    "prove an increase in market demand."
)

doc.add_heading("10. Conclusion", level=1)
doc.add_paragraph(
    "The Week 4 analysis successfully generated five "
    "visualizations and engineered useful features. "
    "The results provide a foundation for further "
    "customer sentiment and product analysis."
)

doc.save("Week4_Report.docx")
print("Week 4 Word report generated successfully.")