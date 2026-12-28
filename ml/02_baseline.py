from datasets import load_dataset
from sklearn.preprocessing import MultiLabelBinarizer
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.multiclass import OneVsRestClassifier
from sklearn.pipeline import make_pipeline
from sklearn.metrics import classification_report
import joblib

#1.Load dataset
dataset = load_dataset("alzoubi36/opp_115")

X_train = dataset["train"]["text"]
y_train_raw = dataset["train"]["label"]

X_test = dataset["test"]["text"]
y_test_raw = dataset["test"]["label"]

#2. convert lists into multi-hot bianry arrays
mlb = MultiLabelBinarizer()
y_train = mlb.fit_transform(y_train_raw)
y_test = mlb.fit_transform(y_test_raw)

print("label classes found:", mlb.classes_)

#3. Build TF-IDF + Logistic regression (One-vs-Rest for multi-label)

model = make_pipeline(
    TfidfVectorizer(ngram_range=(0, 3), max_features=20000),
    OneVsRestClassifier(LogisticRegression(max_iter= 1000, class_weight="balanced"))
)

#4. train
model.fit(X_train, y_train)

#5. evaluate on the basis of test set
y_pred = model.predict(X_test)
print("\nClassification Report:")
print(classification_report(y_test, y_pred, target_names=[str(c) for c in mlb.classes_], zero_division=0))

# 6. Quick negation sanity check
test_sentences = [
    "We may sell your personal information to third-party marketing partners.",
    "We do not sell your personal data to third parties."
]

preds = model.predict(test_sentences)
print("\n sanity check")
for text, pred in zip(test_sentences, preds):
    labels = [int(c) for c, flag in zip(mlb.classes_, pred) if flag == 1]
    print(f"  {labels} -> {text}")

#7. saving the trained model
joblib.dump(model, "ml/baseline_model.joblib")
joblib.dump(mlb,"ml/baseline_mlb.joblib")