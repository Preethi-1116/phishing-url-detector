import re
from urllib.parse import urlparse
import joblib
import streamlit as st

model = joblib.load("model.pkl")

def reasons(url):
    full = url if "://" in url else "http://" + url
    host = urlparse(full).hostname or ""
    found = []
    if re.fullmatch(r"\d{1,3}(\.\d{1,3}){3}", host):
        found.append("Uses an IP address instead of a name")
    if "@" in url:
        found.append("Has an @ symbol, which can hide the real site")
    if host.count(".") >= 3:
        found.append("Too many dots in the site name")
    if host.count("-") >= 2:
        found.append("Many hyphens in the site name")
    if len(url) > 75:
        found.append("Very long link")
    words = [w for w in ["login", "verify", "secure", "update", "account"] if w in url.lower()]
    if words:
        found.append("Has bait words: " + ", ".join(words))
    return found

st.title("Phishing URL Detector")
url = st.text_input("Paste a link").strip()

if st.button("Check") and url:
    clean = re.sub(r"^(https?://)?(www\.)?", "", url.lower())
    bad = model.predict_proba([clean])[0][list(model.classes_).index("bad")]
    if bad > 0.5:
        st.error(f"Suspicious! Risk: {bad:.0%}")
    else:
        st.success(f"Looks safe. Risk: {bad:.0%}")

    st.subheader("Warning signs")
    found = reasons(url)
    for r in found:
        st.warning(r)
    if not found:
        st.write("No common warning signs found.")