# Phishing URL Detector

A machine learning web app that checks whether a link looks like phishing.

**Live demo:** https://phishing-url-detector-gqxysn6trg6qj4be36muot.streamlit.app/

## Features
- Risk score for any URL
- Rule-based warning signs (IP address, bait words, many dots or hyphens)

## Model
TF-IDF + Linear SVM (calibrated), trained on a Kaggle phishing URL dataset plus top sites from the Tranco list.
Test results: 97% accuracy, 90% of phishing URLs caught.

## Model comparison
| Model | Accuracy | Phishing caught |
|---|---|---|
| Linear SVM | 97.0% | 90.8% |
| Naive Bayes | 95.6% | 80.7% |
| Logistic Regression | 95.4% | 89.7% |

## Limitations
It only reads the URL text, not the page, so it can be wrong.

## Tech
Python, pandas, scikit-learn, Streamlit
