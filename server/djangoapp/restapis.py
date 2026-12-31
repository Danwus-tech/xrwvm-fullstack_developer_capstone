# Uncomment the imports below before adding the function code
import requests
import os
from urllib.parse import quote
from dotenv import load_dotenv

load_dotenv()

backend_url = os.getenv(
    'backend_url',
    default="http://localhost:3030"
).rstrip('/')

sentiment_analyzer_url = os.getenv(
    'sentiment_analyzer_url',
    default="http://localhost:5050"
).rstrip('/')


# Function to communicate with the backend API
def get_request(endpoint, **kwargs):
    request_url = f"{backend_url}/{endpoint.lstrip('/')}"

    print("GET from {}".format(request_url))

    try:
        response = requests.get(
            request_url,
            params=kwargs,
            timeout=15
        )
        response.raise_for_status()
        return response.json()

    except requests.RequestException as err:
        print("Network exception occurred:", err)
        return None


# Function to analyze review sentiments
def analyze_review_sentiments(text):
    request_url = (
        sentiment_analyzer_url +
        "/analyze/" +
        quote(text, safe='')
    )

    try:
        response = requests.get(request_url, timeout=15)
        response.raise_for_status()
        return response.json()

    except requests.RequestException as err:
        print("Sentiment analysis error:", err)
        return None


# Function to post a review to the backend
def post_review(data_dict):
    request_url = backend_url + "/insert_review"

    try:
        response = requests.post(
            request_url,
            json=data_dict,
            timeout=15
        )
        response.raise_for_status()
        return response.json()

    except requests.RequestException as err:
        print("Network exception occurred:", err)
        return None