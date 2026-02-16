# FastAPI is the web framework that lets us create API routes like /health and /predict.
from fastapi import FastAPI

# BaseModel (from Pydantic) defines the expected JSON input and validates types automatically.
from pydantic import BaseModel

# This creates the API app object that Uvicorn runs.
app = FastAPI()

# This class describes the JSON body required by POST /predict.
# If a field is missing or has the wrong type, FastAPI returns a validation error.
class HouseInput(BaseModel):
    bedrooms: int 
    bathrooms: float
    sqft: float


# Root endpoint: quick confirmation that the API is running.
@app.get("/")
def root():
    return {"message": "API is running successfully!"}

# Health endpoint: commonly used by monitoring tools and deployment checks.
@app.get("/health")
def health():
    # Simple JSON response to show service status.
    return {"status": "ok"}


# Prediction endpoint: accepts validated house features and returns a predicted price.
@app.post("/predict")
def predict(data: HouseInput):
    # Demo formula (placeholder for a real ML model in production).
    pred = data.bedrooms * 50000 + data.bathrooms * 20000 + data.sqft * 120

    # Return structured JSON with prediction, model version, and the input used.
    return {
        "predicted_price": round(pred, 2), 
        "model_version": "v0.1-drill",
        "input_data": data.model_dump()
    }