# Week 2 — Beauty Review Sentiment Analysis

This folder contains a beginner-friendly Python workflow for the YuvaIntern Week 2 data sourcing and initial analysis plan.

## Dataset
Download a permitted CSV from the dataset provider, read its dataset card and license, then save it as `data/raw/reviews.csv` in the repository root. Suggested sources:
- https://huggingface.co/datasets/jts12345/natashamessier_sephora-skincare-reviews-and-sentiment
- https://huggingface.co/datasets/happyendpoint/sephora-us-product-reviews

Do not upload raw review datasets, reviewer identifiers, or data whose license prohibits redistribution.

## Run on Windows
```bash
py -m venv .venv
.venv\Scripts\activate
pip install -r week2/requirements.txt
python week2/analyze_reviews.py
```

Expected input columns: a review text field and optionally a rating field. The script recognizes common column names. If your dataset uses different names, update the candidate lists at the top of the script.

## Outputs
The script writes a cleaned CSV to `data/processed/cleaned_reviews.csv`, a summary to `outputs/week2_summary.txt`, and charts to `outputs/figures/`.

Sentiment is estimated using VADER as a simple baseline. Inspect sample predictions manually; automated sentiment can misread sarcasm, slang, mixed languages and context. The script reports descriptive patterns only and does not claim causal relationships or model accuracy.
