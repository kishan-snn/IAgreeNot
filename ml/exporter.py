import json
import joblib

model = joblib.load("ml/baseline_model.joblib")
mlb = joblib.load("ml/baseline_mlb.joblib")

vectorizer = model.named_steps["tfidfvectorizer"]
clf = model.named_steps["onevsrestclassifier"]

export = {
    "classes": [int(c) for c in mlb.classes_],
    "vocabulary": {k: int(v) for k, v in vectorizer.vocabulary_.items()},
    "idf": vectorizer.idf_.tolist(),
    "ngram_range": list(vectorizer.ngram_range),
    "estimators": [
        {
            "coef": est.coef_[0].tolist(),
            "intercept": float(est.intercept_[0]),
        }
        for est in clf.estimators_
    ],
}

with open("extension/model.json", "w") as f:
    json.dump(export, f)

print("saved extension/model.json")