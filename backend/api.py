from fastapi import FastAPI
from pydantic import BaseModel
import pickle
import re

# load model & vectorizer
model = pickle.load(open("model.pkl", "rb"))
vectorizer = pickle.load(open("vectorizer.pkl", "rb"))

app = FastAPI(title="Fake News Detection API")

# request schema
class NewsRequest(BaseModel):
    text: str

# text cleaning
def clean_text(text):
    text = text.lower()
    text = re.sub(r'\[.*?\]', '', text)
    text = re.sub(r'[^a-zA-Z\s]', '', text)
    return text

@app.get("/")
def home():
    return {"message": "Fake News Detection API is running"}

@app.post("/predict")
def predict_news(request: NewsRequest):
    cleaned = clean_text(request.text)
    vect = vectorizer.transform([cleaned])

    pred = model.predict(vect)[0]
    prob = model.predict_proba(vect)[0]
    confidence = round(max(prob) * 100, 2)

    return {
        "prediction": "Real News" if pred == 1 else "Fake News",
        "confidence": confidence
    }
