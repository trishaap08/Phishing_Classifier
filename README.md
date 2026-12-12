# 🛡️ PhishRadar – Hybrid-Feature Phishing URL & Subject Classifier

An AI-powered phishing detection system that uses Machine Learning to identify suspicious URLs and email subjects and classify them as **Phishing** or **Legitimate**.

## 📌 Project Overview

PhishRadar is a machine learning-based phishing detection application designed to identify potentially malicious URLs and suspicious email content.

The project combines machine learning, feature extraction, and a web-based API to provide phishing predictions and risk assessments.

The application is designed to support:
- URL-based phishing detection.
- Email subject analysis.
- Machine learning-based classification.
- Phishing probability estimation.
- Scan history management.
- User feedback collection.
- Statistical analysis of scan results.

## 🎯 Objectives

- Detect phishing URLs using machine learning.
- Extract meaningful URL characteristics.
- Analyze suspicious email subject text.
- Classify inputs as phishing or legitimate.
- Provide prediction probabilities.
- Store scan records and feedback in MongoDB Atlas.
- Provide REST APIs through FastAPI.

## 🛠️ Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Model Development | Google Colab |
| Data Processing | Pandas, NumPy |
| Machine Learning | Scikit-learn |
| Feature Extraction | TF-IDF |
| Model Storage | Joblib |
| Backend | FastAPI |
| API Server | Uvicorn |
| Database | MongoDB Atlas |
| Database Integration | PyMongo |
| API Testing | Postman |
| Version Control | Git & GitHub |

## 📂 Project Structure

```text
Phishing_Classifier/
│
├── backend/
│   ├── models/
│   │   ├── phish_model.joblib
│   │   └── metrics.json
│   │
│   ├── database.py
│   ├── main.py
│   ├── ml_model.py
│   └── schemas.py
│
├── notebooks/
│   └── PS3_PhishRadar_Colab.ipynb
│
├── model/
│
├── .env.example
├── .gitignore
├── README.md
└── requirements.txt
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/Phishing_Classifier.git
```

### 2. Navigate to the Project Directory

```bash
cd Phishing_Classifier
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate Virtual Environment

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

**Windows CMD:**

```cmd
venv\Scripts\activate.bat
```

### 5. Install Dependencies


## AI Assistance

### ChatGPT Conversation Links

1. https://chatgpt.com/share/6b1d2ad2-a3b8-83ee-8b5d-10e132201421
2. https://chatgpt.com/share/6b1d3550-db8c-83ee-9c36-48c09d766191
