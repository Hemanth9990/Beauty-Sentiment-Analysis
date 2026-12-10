\# Beauty \& Skincare Customer Sentiment Analysis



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

