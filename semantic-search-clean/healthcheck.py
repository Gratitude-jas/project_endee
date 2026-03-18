import requests

try:
    resp = requests.get("http://localhost:8091/api/v1/health")
    print("Status:", resp.status_code)
    print("Body:", resp.text)
except Exception as e:
    print("Error:", e)