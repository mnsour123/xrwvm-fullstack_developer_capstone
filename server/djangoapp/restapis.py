import requests
import os
from dotenv import load_dotenv

load_dotenv()

backend_url = os.getenv(
    'backend_url', default="http://localhost:3030")
sentiment_analyzer_url = os.getenv(
    'sentiment_analyzer_url',
    default="http://localhost:5050/")


def get_request(endpoint, **kwargs):
    """Generic GET request to the Node.js backend"""
    try:
        url = f"{backend_url}{endpoint}"
        response = requests.get(url, params=kwargs)
        if response.status_code == 200:
            return response.json()
        else:
            print(f"GET {url} failed with status {response.status_code}")
            return None
    except Exception as e:
        print(f"Error in GET request: {e}")
        return None


def analyze_review_sentiments(text):
    """Analyze sentiment of review text using NLP microservice"""
    try:
        request_url = f"{sentiment_analyzer_url}analyze/{text}"
        response = requests.get(request_url)
        if response.status_code == 200:
            return response.json()
        else:
            print(f"Sentiment analysis failed with status {response.status_code}")
            return {"sentiment": "neutral"}
    except Exception as e:
        print(f"Error in sentiment analysis: {e}")
        return {"sentiment": "neutral"}


def post_review(data_dict):
    """POST a new review to the Node.js backend"""
    try:
        url = f"{backend_url}/api/review"
        response = requests.post(url, json=data_dict)
        if response.status_code == 200 or response.status_code == 201:
            return response.json()
        else:
            print(f"POST review failed with status {response.status_code}")
            return None
    except Exception as e:
        print(f"Error posting review: {e}")
        return None
