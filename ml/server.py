from pathlib import Path
import joblib
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

BASE_DIR = Path(__file__).parent
model = joblib.load(BASE_DIR / "baseline_model.joblib")
mlb = joblib.load(BASE_DIR/ "baseline_mlb.joblib")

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

    preds = model.predict(req.texts)
    labels = mlb.inverse_transform(preds)
    return {"predictions": [[int(label) for label in row] for row in labels]}