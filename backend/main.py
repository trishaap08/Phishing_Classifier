
from fastapi import FastAPI, HTTPException

from datetime import datetime, timezone

from bson import ObjectId

from .database import (
    scans_collection,
    feedback_collection
)

from .ml_model import predict_url

from .schemas import (
    ScanRequest,
    FeedbackRequest
)


app = FastAPI(

    title="Phishing Classifier API",

    description="Machine learning based phishing URL detection",

    version="1.0.0"

)


@app.get("/")
def home():

    return {

        "message": "Phishing Classifier API is running",

        "status": "success"

    }


@app.get("/health")
def health():

    return {

        "status": "healthy"

    }


@app.post("/scan")
def scan_url(request: ScanRequest):

    try:

        url = str(request.url)

        result = predict_url(url)

        scan_document = {

            "url": url,

            "prediction": result["prediction"],

            "phishing_probability": result[
                "phishing_probability"
            ],

            "features": result["features"],

            "created_at": datetime.now(timezone.utc)

        }

        inserted = scans_collection.insert_one(
            scan_document
        )

        return {

            "scan_id": str(inserted.inserted_id),

            **result

        }

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )


@app.get("/stats")
def get_stats():

    total = scans_collection.count_documents({})

    phishing = scans_collection.count_documents({
        "prediction": "Phishing"
    })

    legitimate = scans_collection.count_documents({
        "prediction": "Legitimate"
    })

    return {

        "total_scans": total,

        "phishing_detected": phishing,

        "legitimate_detected": legitimate

    }


@app.post("/feedback")
def submit_feedback(request: FeedbackRequest):

    try:

        feedback_document = {

            "scan_id": request.scan_id,

            "is_correct": request.is_correct,

            "comments": request.comments,

            "created_at": datetime.now(timezone.utc)

        }

        feedback_collection.insert_one(
            feedback_document
        )

        return {

            "message": "Feedback submitted successfully"

        }

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )


@app.get("/model-info")
def model_info():

    import json
    import os

    metrics_path = os.path.join(
        os.path.dirname(__file__),
        "models",
        "metrics.json"
    )

    with open(metrics_path, "r") as f:

        metrics = json.load(f)

    return metrics
