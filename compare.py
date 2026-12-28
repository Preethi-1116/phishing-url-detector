import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.naive_bayes import MultinomialNB
from sklearn.svm import LinearSVC
from sklearn.metrics import accuracy_score, recall_score

data = pd.read_csv("phishing_site_urls.csv")
top = pd.read_csv("https://tranco-list.eu/top-1m.csv.zip", names=["rank", "URL"], nrows=50000)
top["Label"] = "good"
data = pd.concat([data, top[["URL", "Label"]]]).drop_duplicates(subset="URL")
urls = data["URL"].str.lower().str.replace(r"^(https?://)?(www\.)?", "", regex=True)

X_train, X_test, y_train, y_test = train_test_split(
    urls, data["Label"], test_size=0.2, random_state=42, stratify=data["Label"])

vec = TfidfVectorizer(token_pattern=r"[a-z0-9]+")
X_train = vec.fit_transform(X_train)
X_test = vec.transform(X_test)

models = {
    "Logistic Regression": LogisticRegression(max_iter=1000, class_weight="balanced"),
    "Naive Bayes": MultinomialNB(),
    "Linear SVM": LinearSVC(class_weight="balanced"),
}

for name, m in models.items():
    m.fit(X_train, y_train)
    p = m.predict(X_test)
    print(f"{name}: accuracy {accuracy_score(y_test, p):.1%}, fake caught {recall_score(y_test, p, pos_label='bad'):.1%}")