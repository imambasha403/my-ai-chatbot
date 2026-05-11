import os

print("GROQ_API_KEY set?      ", bool(os.getenv("GROQ_API_KEY")))
print("GROQ_API_KEY prefix:   ", os.getenv("GROQ_API_KEY", "")[:5])

print("GOOGLE_API_KEY set?    ", bool(os.getenv("GOOGLE_API_KEY")))
print("GOOGLE_API_KEY prefix: ", os.getenv("GOOGLE_API_KEY", "")[:5])

print("ELEVENLABS_API_KEY set?", bool(os.getenv("ELEVENLABS_API_KEY")))
print("ELEVENLABS_API_KEY pre:", os.getenv("ELEVENLABS_API_KEY", "")[:7])
