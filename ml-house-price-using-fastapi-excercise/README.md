# FastAPI Excercise

This is a beginner project to practice the core idea of **model serving** with FastAPI.

Instead of keeping prediction logic inside a notebook, this project exposes it through an API so other apps (or users) can request predictions.

## Why this is important

- expose the model through an API endpoint
- validate incoming input safely
- return structured JSON responses
- add a health endpoint so systems can check if your service is alive

This project teaches those exact foundations.

## What this API does

Current endpoints:

- `GET /` → quick root message
- `GET /health` → health check response
- `POST /predict` → returns a simple house-price prediction

Prediction input fields:

- `bedrooms` (int)
- `bathrooms` (float)
- `sqft` (float)

## Prerequisites

- Python 3.10+
- Terminal access (macOS/Linux)

## Setup

From this folder (`ml-house-price-using-fastapi-excercise`):

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

## Run the API

```bash
python -m uvicorn app:app --reload
```

Open:

- Docs UI: http://127.0.0.1:8000/docs
- Root endpoint: http://127.0.0.1:8000/
- Health endpoint: http://127.0.0.1:8000/health

## Example request and response

### Request (`POST /predict`)

```json
{
  "bedrooms": 3,
  "bathrooms": 2,
  "sqft": 1800
}
```

### Example response

```json
{
  "predicted_price": 406000.0,   
  "model_version": "v0.1-drill",
  "input_data": {
    "bedrooms": 3,
    "bathrooms": 2.0,
    "sqft": 1800.0
  }
}
```

## Quick curl tests

```bash
curl http://127.0.0.1:8000/health
```

```bash
curl -X POST "http://127.0.0.1:8000/predict" \
  -H "Content-Type: application/json" \
  -d '{"bedrooms":3,"bathrooms":2,"sqft":1800}'
```

## Troubleshooting

### `python: command not found`

Use `python3` to create the virtual environment, then activate it:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

After activation, `python` should work.

### `uvicorn: command not found`

Install dependencies inside the active virtual environment:

```bash
python -m pip install -r requirements.txt
```

### `Error loading ASGI app` or import errors

Make sure you are in the same folder as `app.py` when running:

```bash
python -m uvicorn app:app --reload
```

### 404 at `/`

This project includes a root endpoint now. If you still get 404, stop and restart the server.

## Next steps (recommended)

- Add input constraints (e.g., `bedrooms >= 1`, `sqft > 0`)
- Add tests with `pytest` for `/health` and `/predict`
- Replace formula with a real trained model
- Add Docker so the API is portable

---

## Results



### FastAPI Docs steps 

## Step 1:
## Try it out
![FastAPI Docs](images/step1.png)

## Step 2: 
## Edit Values for # bedrooms, # bathrooms, sqft
![FastAPI Docs](images/step2.png)

## Step 3:
## Execute  
![FastAPI Docs](images/step3.png)


### Prediction Response
## Prediction
![Prediction Response](images/predict-response1.png)

## Image from fastapi download
![Prediction Response](images/predict-response2.png)


