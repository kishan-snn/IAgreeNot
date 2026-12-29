from pathlib import Path
import joblib
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

BASE_DIR = Path(__file__).parent
model = joblib.load(BASE_DIR / "baseline_model.joblib")
mlb = joblib.load(BASE_DIR/ "baseline_mlb.joblib")

#adjusting the cutoff for higher accuracy
THRESHOLD = 0.65

LABEL_NAMES = {
    0: "Data Retention",
    1: "Data Security",
    2: "Do Not Track",
    3: "First Party Collection/Use",
    4: "International and Specific Audiences",
    5: "Introductory/Generic",
    6: "Policy Change",
    7: "Practice Not Covered",
    8: "Privacy Contact Information",
    9: "Third Party Sharing/Collection",
    10: "User Access, Edit and Deletion",
    11: "User Choice/Control",
}

app = FastAPI()

#allowing request from any server for testing
app.add_middleware(
    CORSMiddleware,
    allow_origins= ["*"],
    allow_methods = ["POST"],
    allow_headers = ["Content-Type"],
)

class predicRequest(BaseModel):
    texts: list[str]

@app.post("/predict")
def predict(req: predicRequest):
    if not req.texts:
        return {"predictions": []}

    probs = model.predict_proba(req.texts)
    predictions = []

    for row in probs:
        matched = []

        for i, p in enumerate(row):
            if p>= THRESHOLD:
                label_id = int(mlb.classes_[i])
                label_name = LABEL_NAMES[label_id]
                matched.append(label_name)

        predictions.append(matched)

    return {"predictions": predictions}