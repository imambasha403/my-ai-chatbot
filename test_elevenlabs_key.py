import env_loader   # ✅ loads .env
import os
from elevenlabs.client import ElevenLabs

# 1️⃣ Read API key from environment
api_key = os.getenv("ELEVENLABS_API_KEY")

print("DEBUG | ELEVENLABS_API_KEY =", api_key)
print("DEBUG | length            =", len(api_key or ""))

# 2️⃣ Create ElevenLabs client
client = ElevenLabs(api_key=api_key)

# 3️⃣ Simple test: list voices
try:
    voices = client.voices.get_all()
    print("✅ ElevenLabs key works!")
    print("🎤 Number of voices:", len(voices.voices))
except Exception as e:
    print("❌ ElevenLabs key failed:", e)
