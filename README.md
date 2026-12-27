# Waste Classification API

CNN inference API built with FastAPI and TensorFlow/Keras for an academic computer-vision project by Khalid Salhi.

**Frontend:** [Deep Learning Projects](https://github.com/khalidsl/deep-learning-projects) · [Web demo](https://deep-learning-projects-one.vercel.app/)

## Model

- Nine classes: battery, cardboard, glass, metal, organic, paper, plastic, textile, and trash.
- Input: RGB image resized to 64 × 64 pixels.
- Trained with Adam and balanced oversampling; model exported in float16 (see `classes.json`).
- Recorded test accuracy: **72.08%** (from the model metadata). This is an academic test-set result, not a guarantee of performance in real sorting conditions.

## Architecture

```mermaid
flowchart LR
    A[Image upload or camera frame] --> B[FastAPI]
    B --> C[Decode RGB and resize]
    C --> D[Keras CNN]
    D --> E[Predicted class, confidence, top 3]
    E --> F[React interface]
```

## Run locally

Create a Python virtual environment, then install the requirements. The requirements pin TensorFlow CPU to a release candidate; use a compatible Python installation.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn app:app --reload --host 127.0.0.1 --port 8000
```

Model weights (`waste_cnn.keras`) and class metadata (`classes.json`) are included. Interactive API documentation: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs).

## API endpoints

| Method | Endpoint | Purpose |
| --- | --- | --- |
| GET | `/health` | Service status, class names, and input dimensions |
| POST | `/predict` | Image classification using multipart form field `file`; returns `classe`, `confiance`, and `top3` |

```powershell
curl.exe http://127.0.0.1:8000/health
curl.exe -X POST -F "file=@image.jpg" http://127.0.0.1:8000/predict
```

The API rejects empty or invalid images and files larger than 10 MB. Confidence values are the model's scores, not calibrated guarantees.

## Deployment

The `Procfile` contains the service startup command. Set `CORS_ORIGINS` to the precise frontend origin(s), comma-separated if needed. The default `*` is intended for local development; restrict it in production.

In the separate React frontend, set `VITE_API_URL` to the API base URL (without `/predict`) before building.

## Repository

- `app.py` — FastAPI application and inference logic
- `classes.json` — class labels and model metadata
- `waste_cnn.keras` — trained model
- `requirements.txt` — Python dependencies
- `Procfile` — deployment startup command

This is an academic demonstrator, not a validated industrial sorting system.
