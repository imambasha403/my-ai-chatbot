import env_loader

import os
from langchain_google_genai import ChatGoogleGenerativeAI

api_key = os.getenv("GOOGLE_API_KEY")
print("GOOGLE_API_KEY =", api_key)
print("len =", len(api_key or ""))

# If GOOGLE_API_KEY is in env, ChatGoogleGenerativeAI will pick it up automatically,
# but we can also pass it explicitly:
llm = ChatGoogleGenerativeAI(
    model="gemini-2.0-flash",
    temperature=0.3,
    # google_api_key=api_key,  # optional if env var is set
)

try:
    resp = llm.invoke("Say 'Gemini key OK' in one short sentence.")
    print("✅ Gemini key OK:", resp.content)
except Exception as e:
    print("❌ Gemini key failed:", e)
