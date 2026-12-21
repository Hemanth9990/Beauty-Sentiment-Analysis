
---

## Week 2 – Beauty Brand Sentiment Analysis

### Project Overview

This project analyzes 40,246 Sephora beauty and skincare
customer reviews using rating-based and NLP-based
sentiment analysis.

### Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- NLTK VADER

### Project Workflow

1. Dataset inspection
2. Data cleaning
3. Duplicate detection and removal
4. Dataset merging
5. Rating-based sentiment analysis
6. NLP-based sentiment analysis
7. Brand sentiment analysis
8. Data visualization
9. Sentiment comparison

### Analysis Results

| Sentiment | Rating-Based | NLP-Based |
|-----------|-------------|-----------|
| Positive  | 69.44%      | 81.18%    |
| Negative  | 22.37%      | 14.84%    |
| Neutral   | 8.19%       | 3.98%     |

### Key Findings

- Total reviews analyzed: 40,246
- Sentiment agreement: 75.35%
- Positive sentiment was the dominant category.
- Identified brands with positive and negative customer sentiment.

### Visualizations

#### Overall Sentiment
![Overall Sentiment](week2_final/figures/overall_sentiment.png)

#### Top 10 Brands
![Top 10 Brands](week2_final/figures/top_10_brands.png)

#### Negative Sentiment Brands
![Negative Sentiment](week2_final/figures/negative_sentiment_brands.png)

#### Rating vs NLP
![Rating vs NLP](week2_final/figures/rating_vs_nlp.png)

#### Sentiment Agreement
![Sentiment Agreement](week2_final/figures/sentiment_agreement.png)

#### Sentiment Heatmap
![Sentiment Heatmap](week2_final/figures/sentiment_heatmap.png)

### Internship Report

[Download Week 2 Report](week2_final/YuvaIntern_Week_2_Beauty_Sentiment_Report.docx)

### Learning Outcomes

- Data preprocessing
- Natural Language Processing (NLP)
- Sentiment classification
- Exploratory Data Analysis
- Data visualization
- Brand performance analysis

---\# Beauty \& Skincare Customer Sentiment Analysis



\## Project Overview

This project analyzes real-world beauty and skincare customer reviews to understand customer satisfaction, product ratings, customer sentiment, and common complaints.



The project uses Python, Pandas, NumPy, Matplotlib, Seaborn, NLTK and TextBlob to perform data cleaning, exploratory data analysis and sentiment analysis.



\## Objectives

\- Analyze customer reviews and ratings.

\- Identify positive, negative and neutral customer sentiments.

\- Find highly rated beauty products.

\- Identify common customer complaints.

\- Understand customer satisfaction patterns through visualizations.



\## Dataset

\*\*Source:\*\* \[Sephora US Product Reviews – Hugging Face](https://huggingface.co/datasets/happyendpoint/sephora-us-product-reviews)



The dataset contains 1,500 customer reviews covering 30 products.



Dataset files are not included in this repository. Download `reviews.csv` from the source and place it inside the `data` folder.



\*\*Attribution:\*\* Happy Endpoint and Sephora US.



\## Technologies Used

\- Python

\- Pandas

\- NumPy

\- Matplotlib

\- Seaborn

\- NLTK

\- TextBlob



\## Project Structure



```text

Beauty\_Sentiment\_Analysis/

│

├── data/

├── main.py

├── inspect\_dataset.py

├── inspect\_key\_columns.py

├── check\_columns.py

├── clean\_data.py

├── eda\_analysis.py

├── sentiment\_analysis.py

├── complaint\_analysis.py

├── requirements.txt

├── .gitignore

└── README.md

```



\## Analysis Results



After cleaning, 1,498 reviews were retained.



| Sentiment | Reviews | Percentage |

|---|---:|---:|

| Positive | 1,274 | 85.05% |

| Negative | 182 | 12.15% |

| Neutral | 42 | 2.80% |



\### Key Findings

\- Positive reviews represent the largest sentiment category.

\- Negative reviews help identify customer dissatisfaction.

\- Dryness, price, oily skin and skin irritation were among the identified complaint categories.

\- Product ratings and customer sentiment provide different perspectives on satisfaction.



\## Visualizations



The project generates:

\- Customer rating distribution

\- Sentiment distribution

\- Top-rated products

\- Customer complaint analysis



\## How to Run



\### 1. Clone the repository



```bash

git clone YOUR\_GITHUB\_REPOSITORY\_URL

```



\### 2. Open the project folder



```bash

cd Beauty-Sentiment-Analysis

```



\### 3. Install dependencies



```bash

pip install -r requirements.txt

```



\### 4. Download the dataset



Download `reviews.csv` from the dataset source and place it in the `data` folder.



\### 5. Run the analysis



```bash

python clean\_data.py

python eda\_analysis.py

python sentiment\_analysis.py

python complaint\_analysis.py

```



\## Learning Outcomes

\- Data cleaning and preprocessing

\- Exploratory Data Analysis (EDA)

\- Data visualization

\- Text processing

\- Sentiment classification

\- Customer complaint analysis



\## Author

\*\*Hemanth Meesala\*\*



GitHub: \[Hemanth9990](https://github.com/Hemanth9990)



\---



\*Developed as a beginner Data Science project for learning and practical analysis.\*


## Week 3 – Data Preprocessing and Visualization

### Tasks Completed
- Data cleaning
- Missing value handling
- Duplicate record removal
- Outlier detection using IQR
- Data normalization using MinMaxScaler
- Exploratory data visualization

### Data Cleaning Results

| Description | Count |
|---|---:|
| Original Product Records | 4256 |
| Cleaned Product Records | 4256 |
| Original Review Records | 40324 |
| Cleaned Review Records | 40294 |
| Duplicate Reviews Removed | 30 |

### Visualizations
- Price Distribution
- Top Brands
- Rating Distribution
- Correlation Heatmap

### Technologies Used
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
