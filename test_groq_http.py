import env_loader
import os
import requests

api_key = os.getenv("GROQ_API_KEY")
print("DEBUG | GROQ_API_KEY =", api_key)
print("DEBUG | length       =", len(api_key or ""))

url = "https://api.groq.com/openai/v1/models"
headers = {
    "Authorization": f"Bearer {api_key}",
}

resp = requests.get(url, headers=headers)
print("Status code:", resp.status_code)
print("Body:", resp.text[:300])
