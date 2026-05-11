import env_loader
import os
from groq import Groq

api_key = os.getenv("GROQ_API_KEY")
print("DEBUG | GROQ_API_KEY =", api_key)
print("DEBUG | length       =", len(api_key or ""))

client = Groq(api_key=api_key)

try:
    models = client.models.list()
    print("✅ Groq key works! Models count:", len(models.data))
except Exception as e:
    print("❌ Groq key failed:", e)
