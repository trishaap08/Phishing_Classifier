
import os

from pymongo import MongoClient
from dotenv import load_dotenv

# Load environment variables from project root
load_dotenv(
    os.path.join(
        os.path.dirname(__file__),
        "..",
        ".env"
    )
)

MONGODB_URI = os.getenv("MONGODB_URI")
DATABASE_NAME = os.getenv(
    "DATABASE_NAME",
    "phishing_classifier"
)

if not MONGODB_URI:
    raise ValueError("MONGODB_URI is missing in .env")

client = MongoClient(
    MONGODB_URI,
    serverSelectionTimeoutMS=10000
)

# Verify database connection
client.admin.command("ping")

db = client[DATABASE_NAME]

# Collections
scans_collection = db["scans"]
feedback_collection = db["feedback"]

print("MongoDB Atlas connected successfully!")
