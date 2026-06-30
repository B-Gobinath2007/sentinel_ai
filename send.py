import requests

url = "http://localhost:5678/webhook-test/sentinel ai"

data = {
    "message": "Motion detected",
    "threat": True
}

requests.post(url, json=data)