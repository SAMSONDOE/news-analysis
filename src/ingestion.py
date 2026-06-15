import requests
import json
from datetime import datetime
import os
import boto3

# =========================
# NEWS API CONFIG
# =========================
API_KEY = "9ccdfa71f08a4ab58ce7ac62e96a6081"

# =========================
# AWS S3 CONFIG
# =========================
BUCKET_NAME = "news-pipeline-rawdatas"

# Create S3 client
s3 = boto3.client("s3")


def fetch_news():

    # News API URL
    url = f"https://newsapi.org/v2/top-headlines?country=us&apiKey={API_KEY}"

    # Fetch data
    response = requests.get(url)

    # Convert response to JSON
    data = response.json()

    # =========================
    # CREATE LOCAL FOLDER
    # =========================
    os.makedirs("/tmp/raw", exist_ok=True)
    # =========================
    # CREATE FILE NAME
    # =========================
    filename = f"/tmp/raw/news_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    # =========================
    # SAVE JSON LOCALLY
    # =========================
    with open(filename, "w") as f:
        json.dump(data, f, indent=4)

    print(f"Saved locally: {filename}")

    # =========================
    # UPLOAD TO AWS S3
    # =========================
    s3.upload_file(filename, BUCKET_NAME, filename)

    print(f"Uploaded to S3 bucket: {BUCKET_NAME}")

    # Return article list
    return data.get("articles", [])


# =========================
# TESTING
# =========================
if __name__ == "__main__":

    articles = fetch_news()

    print(f"Fetched {len(articles)} articles")