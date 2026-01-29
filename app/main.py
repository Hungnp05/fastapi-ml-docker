from fastapi import FastAPI
from app.schemas import PredictRequest, PredictResponse
from app.model.predict import predict

app = FastAPI()

@app.get("/")
def root():
    return {"message": "FastAPI + ML Model 🚀"}

@app.get("/ping")
def ping():
    return {"status": "ok"}

@app.post("/predict", response_model=PredictResponse)
def predict_api(data: PredictRequest):
    y = predict(data.x)
    return {"prediction": y}
