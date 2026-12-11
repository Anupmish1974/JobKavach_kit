"""Simple non-LLM baseline: TF-IDF + logistic regression. Run after prepare_data.py."""
import csv, json
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from prepare_data import SYSTEM

train = list(csv.DictReader(open("train.csv", encoding="utf-8")))
test = list(csv.DictReader(open("test.csv", encoding="utf-8")))
vec = TfidfVectorizer(ngram_range=(1, 2), min_df=1, max_features=30000)
X = vec.fit_transform(r["prompt"].replace(SYSTEM, "") for r in train)
clf = LogisticRegression(max_iter=2000, class_weight="balanced")
clf.fit(X, [json.loads(r["completion"])["risk"] for r in train])
pred = clf.predict(vec.transform(r["text"] for r in test))
flag = [p != "LOW" for p in pred]
pos = [r["label"] == "HIGH" for r in test]
print(f"scams_caught={sum(f and p for f, p in zip(flag, pos))}/{sum(pos)} "
      f"false_alarms={sum(f and not p for f, p in zip(flag, pos))}/{len(pos)-sum(pos)}")
