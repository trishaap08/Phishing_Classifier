
import os
import re
import math
import joblib

from collections import Counter
from urllib.parse import urlparse


BASE_DIR = os.path.dirname(__file__)

MODEL_PATH = os.path.join(
    BASE_DIR,
    "models",
    "phish_model.joblib"
)

# Load trained model
model = joblib.load(MODEL_PATH)


def calculate_entropy(text):

    if not text:
        return 0

    counts = Counter(text)

    entropy = 0

    for count in counts.values():

        probability = count / len(text)

        entropy -= probability * math.log2(probability)

    return entropy


def extract_url_features(url):

    url = str(url).strip()

    parsed = urlparse(
        url if "://" in url else "http://" + url
    )

    domain = parsed.hostname or ""

    special_chars = "@?&=%-_."
    
    special_count = sum(
        url.count(char)
        for char in special_chars
    )

    ip_pattern = r"^(?:\d{1,3}\.){3}\d{1,3}$"

    has_ip = int(
        bool(re.match(ip_pattern, domain))
    )

    digit_count = sum(
        char.isdigit()
        for char in url
    )

    subdomain_count = max(
        len(domain.split(".")) - 2,
        0
    )

    return {

        "url_length": len(url),

        "domain_length": len(domain),

        "digit_count": digit_count,

        "special_char_count": special_count,

        "has_https": int(
            parsed.scheme.lower() == "https"
        ),

        "has_ip": has_ip,

        "subdomain_count": subdomain_count,

        "url_entropy": calculate_entropy(url)

    }


def predict_url(url):

    features = extract_url_features(url)

    # The model was trained with:
    # URL + eight numerical features

    import pandas as pd

    input_data = pd.DataFrame([{

        "URL": url,

        **features

    }])

    probability = model.predict_proba(
        input_data
    )[0][1]

    prediction = int(probability >= 0.5)

    return {

        "prediction": (
            "Phishing" if prediction == 1
            else "Legitimate"
        ),

        "phishing_probability": float(probability),

        "features": features

    }
