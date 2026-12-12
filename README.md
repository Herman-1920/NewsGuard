\# NewsGuard



NewsGuard is a small web app that gives you a quick first opinion on a piece of news. Paste a headline or an article, and it tells you if it looks fake, real or clickbait, along with a confidence score.



It is built with machine learning and is meant as a helpful first check, not the final word. Always double-checks important news with trusted sources.



\## What it does



\- Fake news detection: It checks if a news title or article is fake or real.

\- Clickbait detection: It checks if a headline is clickbait or not.



\## Project structure



NewsGuard/

&#x20; app/               the app that uses our models

&#x20; data/              datasets

&#x20; models/            saved trained models (.pkl)

&#x20; notebooks/         EDA, preprocessing and model training

&#x20; requirements.txt   libraries needed

&#x20; README.md



\## Datasets



\- Fake and Real News dataset from Kaggle (Fake.csv, True.csv)

\- Clickbait dataset (clickbait\_data.csv)



\## How we built it



1. We Cleaned the data at first then EDA was done on both datasets.

2\. Converted text to numbers using TF-IDF.

3\. Trained classifiers with scikit-learn (Linear SVC and Logistic Regression).

4\. Calibrated the models so that they give confidence scores.

5\. Saved the models and connected them to the app.



\## How to run



1\. Clone the repo:

&#x20;  git clone https://github.com/Herman-1920/NewsGuard.git

&#x20;  cd NewsGuard



2\. Install the libraries:

&#x20;  pip install -r requirements.txt



3\. Run the app:

&#x20;  streamlit run app/app.py



\## Tools used



Python, pandas, scikit-learn, matplotlib, seaborn, Streamlit



\## Team



* Shibli Sadik Sifat
* Sayeed Al Mahi Chowdhury
* Fathin Noor Jahin

