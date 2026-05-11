from openai import OpenAI
import os

# Load API key from environment
api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    print("❌ OPENAI_API_KEY not found!")
    print("➡️ Please check your .env file")
    exit()

print("✅ OPENAI_API_KEY found")

# Create OpenAI client
client = OpenAI(api_key=api_key)

try:
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "user", "content": "Say hello in one sentence"}
        ]
    )

    print("✅ OpenAI API key is WORKING!")
    print("AI Response:", response.choices[0].message.content)

except Exception as e:
    print("❌ OpenAI API key test FAILED")
    print("Error:", e)
