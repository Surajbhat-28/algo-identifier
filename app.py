import json
import sys
from contextlib import asynccontextmanager
from pathlib import Path
from typing import Dict, List, Optional

import joblib
import numpy as np
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

BASE_DIR = Path(__file__).resolve().parent
if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))

from complexity import COMPLEXITY_INFO  # noqa: E402

MODEL_PATH = BASE_DIR / "model.pkl"
METRICS_PATH = BASE_DIR / "metrics.json"

model_pipeline = None
metrics_cache: Optional[Dict] = None


def load_artifacts():
    global model_pipeline, metrics_cache
    if model_pipeline is None:
        if not MODEL_PATH.exists():
            raise RuntimeError(f"Model file not found at {MODEL_PATH}. Run train.py first.")
        model_pipeline = joblib.load(MODEL_PATH)
    if metrics_cache is None and METRICS_PATH.exists():
        metrics_cache = json.loads(METRICS_PATH.read_text(encoding="utf-8"))


@asynccontextmanager
async def lifespan(app: FastAPI):
    load_artifacts()
    yield


app = FastAPI(
    title="Algo Identifier API",
    description="ML-powered algorithm classifier for Python and C++ code snippets.",
    version="1.0.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)


class PredictRequest(BaseModel):
    code: str = Field(..., description="Python or C++ source code snippet")
    language: str = Field(default="auto", description="Source language: python, cpp, or auto")


class TopPrediction(BaseModel):
    algorithm: str
    confidence: float


class TimeComplexity(BaseModel):
    best: str
    average: str
    worst: str


class PredictResponse(BaseModel):
    algorithm: str
    confidence: float
    top3: List[TopPrediction]
    time_complexity: TimeComplexity
    space_complexity: str
    explanation: str


@app.get("/health")
def health():
    load_artifacts()
    return {"status": "ok", "model_loaded": model_pipeline is not None}


@app.get("/accuracy")
def get_accuracy():
    load_artifacts()
    if metrics_cache is None:
        raise HTTPException(status_code=404, detail="metrics.json not found. Run train.py first.")
    return metrics_cache


@app.post("/predict", response_model=PredictResponse)
def predict(payload: PredictRequest):
    load_artifacts()
    code = payload.code.strip()
    if not code:
        raise HTTPException(status_code=400, detail="Code snippet cannot be empty.")

    lang = payload.language.strip().lower() if payload.language else "auto"
    if lang in ("c++", "cpp", "c"):
        lang = "cpp"
    elif lang in ("py", "python"):
        lang = "python"
    else:
        lang = "auto"

    probs = model_pipeline.predict_proba([(code, lang)])[0]
    classes = list(model_pipeline.classes_)
    sorted_indices = np.argsort(probs)[::-1]

    top3 = [
        TopPrediction(
            algorithm=str(classes[idx]),
            confidence=round(float(probs[idx]), 4),
        )
        for idx in sorted_indices[:3]
    ]

    best_algo = top3[0].algorithm
    best_conf = top3[0].confidence
    info = COMPLEXITY_INFO.get(best_algo)
    if info is None:
        raise HTTPException(status_code=500, detail=f"Missing complexity metadata for {best_algo}")

    return PredictResponse(
        algorithm=best_algo,
        confidence=best_conf,
        top3=top3,
        time_complexity=TimeComplexity(**info["time_complexity"]),
        space_complexity=info["space_complexity"],
        explanation=info["explanation"],
    )
