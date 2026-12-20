# YuvaIntern Week 2 – Data Sourcing and Initial EDA Plan

## Project
**Beauty Brand Sentiment Analysis Using Customer Reviews**

This document extends the Week 1 project by explaining where beauty-product review data can be obtained, which fields are needed, how data quality will be checked, and how the initial analysis will be performed.

## 1. Problem and research question
Beauty and skincare brands receive many online reviews. Manually reading all feedback makes it difficult to identify customer satisfaction patterns and repeated complaints.

**Research question:** What can publicly available beauty and skincare product reviews tell us about customer sentiment, ratings, and recurring product-related feedback?

## 2. Working hypotheses
- **H1:** Review text contains measurable positive, neutral, and negative sentiment patterns.
- **H2:** Text sentiment is associated with star-rating groups.
- **H3:** Negative reviews contain recurring complaint-related words or themes.

These are hypotheses to test after collecting and analyzing the data, not conclusions.

## 3. Candidate data sources
1. **Sephora US Product Reviews – Hugging Face:** https://huggingface.co/datasets/happyendpoint/sephora-us-product-reviews  
   A small sample described by its dataset card as approximately 1,500 reviews across 30 products. This is a manageable starting point for a beginner.
2. **Sephora Skincare Reviews & Sentiment – Hugging Face:** https://huggingface.co/datasets/jts12345/natashamessier_sephora-skincare-reviews-and-sentiment  
   A larger skincare-focused review dataset. Check the current dataset card, provenance, license, fields, and label-generation method before use.
3. **Amazon All Beauty Reviews – Hugging Face:** https://huggingface.co/datasets/jhan21/amazon-beauty-reviews-dataset  
   A larger beauty-review source that may require sampling and additional processing. Verify license and collection details.
4. **Reddit API documentation:** https://www.reddit.com/dev/api/  
   Optional source for public discussion, subject to API access, terms, rate limits, and privacy requirements.
5. **YouTube Data API comments.list:** https://developers.google.com/youtube/data/reference/rest/v3/comments/list  
   Optional source for public comments on selected beauty-related videos; requires API setup and quota management.

The first implementation should use one documented review dataset rather than combining multiple sources immediately.

## 4. Required variables
- Review text: main input for sentiment analysis.
- Star rating: structured customer evaluation.
- Product name or ID: enables product-level grouping.
- Brand: enables brand-level grouping when available.
- Review date: supports time-based analysis.
- Sentiment label: positive, neutral, or negative, if supplied and documented.
- Optional fields: verified-purchase flag and helpful votes.

The actual column names must be checked after downloading the chosen dataset.

## 5. Collection strategy
1. Read the dataset description, license, attribution, field list, and usage restrictions.
2. Download the CSV or load the dataset using the provider's documented method.
3. Record the source URL, access date, and dataset version where available.
4. Preserve an unchanged raw copy locally in `data/raw/`.
5. Create a separate working copy for cleaning and analysis.
6. Record the number of rows, columns, products, brands, and missing values.
7. Do not upload raw review data or personal identifiers unless the dataset license and terms explicitly allow it.

## 6. Data quality checks
- **Completeness:** count missing review text, ratings, product IDs, brands, and dates.
- **Validity:** check rating ranges, date formats, and empty reviews.
- **Consistency:** standardize inconsistent brand/product labels where appropriate.
- **Duplicates:** identify repeated review IDs or exact duplicate review records.
- **Representativeness:** document platform, product, language, and sampling limitations.
- **Reliability:** verify dataset publisher, provenance, license, and label-generation method.
- **Privacy:** exclude unnecessary reviewer identifiers and report aggregated findings.

Star ratings are not perfect sentiment labels. A review can contain mixed opinions, so rating and text sentiment should be compared rather than assumed to be identical.

## 7. Initial EDA plan
- Dataset shape, column types, unique products/brands, and missing-value percentages.
- Rating counts, percentages, mean, median, and standard deviation.
- Positive, neutral, and negative sentiment counts and percentages.
- Cross-tabulation of text sentiment against rating groups.
- Product or brand comparisons where there are enough reviews.
- Monthly review counts and sentiment patterns if usable dates exist.
- Frequent words and phrases in positive and negative reviews.
- Review length distribution.

Suggested visualizations: rating bar chart, sentiment bar chart, sentiment-versus-rating heatmap, product comparison chart, time-series line chart, and frequent-word chart.

## 8. Statistical approach
Use descriptive statistics first. A chi-square test of independence may be considered to test association between sentiment and rating group if sample size and expected cell counts are adequate. Report sample sizes and practical differences; statistical association does not prove causation.

## 9. Cleaning and preprocessing
1. Inspect the CSV with Pandas using `head()`, `info()`, `shape`, and `isnull().sum()`.
2. Check and remove justified duplicate records.
3. Handle missing essential fields.
4. Convert ratings to numeric values and validate the allowed range.
5. Parse dates consistently.
6. Remove HTML tags and extra whitespace from a separate cleaned-text column.
7. Preserve negation words such as “not” and “never”.
8. Verify any existing sentiment labels before using them.
9. If a model is trained later, avoid data leakage between training and test sets.

## 10. Tools
Python, Pandas, NumPy, Matplotlib, Seaborn, NLTK or VADER, Jupyter Notebook/Google Colab, Git, and GitHub.

## 11. Limitations and ethics
Public online reviews may not represent all customers. Platform sampling, fake or incentivized reviews, language variation, sarcasm, and automated sentiment errors can affect results. Follow dataset licenses and platform terms, avoid exposing personal data, and do not use review sentiment to make medical or clinical claims.

## 12. Expected outputs
- Source comparison and source documentation.
- Cleaned review dataset (kept locally if redistribution is restricted).
- EDA summary and charts.
- Interpretation of the hypotheses based on actual results.
- Final report with limitations and references.

**Important:** This is a planning document. Actual statistical results and conclusions must be added only after running the analysis on the selected dataset.
