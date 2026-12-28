import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.metrics import classification_report
from sklearn.svm import LinearSVC
from sklearn.calibration import CalibratedClassifierCV
data = pd.read_csv("phishing_site_urls.csv").drop_duplicates()
top = pd.read_csv("https://tranco-list.eu/top-1m.csv.zip", names=["rank", "URL"], nrows=50000)
top["Label"] = "good"
data = pd.concat([data, top[["URL", "Label"]]]).drop_duplicates(subset="URL")
urls = data["URL"].str.lower().str.replace(r"^(https?://)?(www\.)?", "", regex=True)

X_train, X_test, y_train, y_test = train_test_split(
    urls, data["Label"], test_size=0.2, random_state=42, stratify=data["Label"])

model = make_pipeline(
    TfidfVectorizer(token_pattern=r"[a-z0-9]+"),
        CalibratedClassifierCV(LinearSVC(class_weight="balanced")))
print("Learning...")
model.fit(X_train, y_train)
print(classification_report(y_test, model.predict(X_test)))
joblib.dump(model, "model.pkl")
print("Saved!")
