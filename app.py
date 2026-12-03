import json, os
from pathlib import Path
import numpy as np
import tensorflow as tf
from fastapi import FastAPI, File, HTTPException, UploadFile
from fastapi.middleware.cors import CORSMiddleware

HERE = Path(__file__).parent
META = json.loads((HERE / "classes.json").read_text(encoding="utf-8"))
CLASSES, IMG_SIZE = META["classes"], tuple(META["img_size"])
model = tf.keras.models.load_model(HERE / "waste_cnn.keras")
if model.output_shape[-1] != len(CLASSES):
    raise ValueError("Le nombre de classes ne correspond pas à la sortie du modèle.")

app = FastAPI(title="Classification de déchets (CNN)")
origins = [origin.strip() for origin in os.environ.get("CORS_ORIGINS", "*").split(",") if origin.strip()]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_methods=["GET", "POST"],
    allow_headers=["*"],
)

MAX_UPLOAD_BYTES = 10 * 1024 * 1024

@app.get("/health")
def health():
    return {"status": "ok", "classes": CLASSES, "img_size": IMG_SIZE}

@app.post("/predict")
async def predict(file: UploadFile = File(...)):
    data = await file.read(MAX_UPLOAD_BYTES + 1)
    if not data:
        raise HTTPException(status_code=400, detail="Le fichier image est vide.")
    if len(data) > MAX_UPLOAD_BYTES:
        raise HTTPException(status_code=413, detail="L’image dépasse la limite de 10 Mo.")
    try:
        img = tf.io.decode_image(data, channels=3, expand_animations=False)
    except (tf.errors.InvalidArgumentError, ValueError):
        raise HTTPException(status_code=400, detail="Fichier image invalide (jpg, png, bmp).")
    x = tf.image.resize(img, IMG_SIZE)[None, ...]
    p = model.predict(x, verbose=0)[0]
    top = np.argsort(p)[::-1][:3]
    return {"classe": CLASSES[int(top[0])], "confiance": float(p[top[0]]),
            "top3": [{"classe": CLASSES[int(i)], "probabilite": float(p[i])} for i in top]}
