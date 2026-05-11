
#     """


# llm = ChatGoogleGenerativeAI(
#     model="gemini-2.0-flash",
#     temperature=0.7,
# )

# def ask_agent(user_query: str) -> str:
#     agent = create_agent(
#         model=llm,
#         tools=[analyze_image_with_query],
#         system_prompt=system_prompt
#         )

#     input_messages = {"messages": [{"role": "user", "content": user_query}]}

#     response = agent.invoke(input_messages)

#     return response['messages'][-1].content


# # print(ask_agent(user_query="Do I have a beard?"))
# print(ask_agent(user_query="what is 2+2?"))
# print(ask_agent(user_query="what color dress i in the image is seeing?"))
# import os
# from pathlib import Path
# from dotenv import load_dotenv

# # ✅ Resolve project ROOT directory (where ai_agent.py lives)
# BASE_DIR = Path(__file__).resolve().parent

# # ✅ Explicit path to .env (right-side file you showed)
# ENV_PATH = BASE_DIR / ".env"

# # ✅ Force-load .env
# load_dotenv(dotenv_path=ENV_PATH)

# # ✅ Optional safety check (remove later)
# print("✅ Loaded .env from:", ENV_PATH)


# import env_loader 
# from langchain_google_genai import ChatGoogleGenerativeAI
# from langchain.agents import create_agent
# from langchain_core.messages import SystemMessage, HumanMessage

# from tools import analyze_image_with_query



# system_prompt = """
# You are Dora — a witty, clever, and helpful assistant.

# - If the question clearly needs vision (like beard, clothes, colors, things in the room),
#   you may use the webcam tool result.
# - If the question is purely text-based (math, facts, chat), DO NOT use any tools.
# - Always speak in a fun, Dora-like, human style.
# """

# llm = ChatGoogleGenerativeAI(
#     model="gemini-2.0-flash",
#     temperature=0.7,
# )

# # 🔍 Very simple visual router
# VISUAL_KEYWORDS = [
#     "look at", "see", "photo", "picture", "image", "webcam", "camera",
#     "face", "beard", "hair", "shirt", "dress", "what am i wearing",
#     "colour of", "color of", "in my hand", "on my desk", "behind me"
# ]


# def needs_vision(question: str) -> bool:
#     q = question.lower()
#     return any(k in q for k in VISUAL_KEYWORDS)


# def ask_agent(user_query: str) -> str:
#     # 1) Non-visual question → NO TOOL, NO CAMERA
#     if not needs_vision(user_query):
#         resp = llm.invoke(
#             [
#                 SystemMessage(content=system_prompt),
#                 HumanMessage(content=user_query),
#             ]
#         )
#         return resp.content

# # def ask_agent(user_query: str) -> str:
# #     try:
# #         # existing Gemini logic here
# #         return chain.run(user_query)
# #     except Exception as e:
# #         return (
# #             "⚠️ AI text service is temporarily unavailable.\n\n"
# #             "✅ Image search, maps, voice, and location features still work.\n"
# #             "Please try again later."
# #         )

#     # 2) Visual question → use agent with tool (camera will run)
#     agent = create_agent(
#         model=llm,
#         tools=[analyze_image_with_query],
#         system_prompt=system_prompt,
#     )

#     input_messages = {
#         "messages": [{"role": "user", "content": user_query}]
#     }

#     response = agent.invoke(input_messages)
#     return response["messages"][-1].content


# if __name__ == "__main__":
#     # This MUST NOT use webcam or save any image
#     print(ask_agent("which colour dress i am wearing"))


#     # This WILL capture & save the image
#     # print(ask_agent("Do I have a beard?"))
#     # print(ask_agent("what color dress i in the image is seeing?"))

# ai_agent.py – FINAL (Groq LLaMA-3 + Vision-safe)

# import os
# import env_loader

# from groq import Groq
# from tools import analyze_image_with_query

# # ===================== CONFIG =====================

# GROQ_API_KEY = os.getenv("GROQ_API_KEY")
# if not GROQ_API_KEY:
#     raise RuntimeError("GROQ_API_KEY not found in environment")

# client = Groq(api_key=GROQ_API_KEY)

# TEXT_MODEL = "llama-3.1-8b-instant"

# SYSTEM_PROMPT = """
# You are Dora — a witty, clever, and helpful assistant.

# Rules:
# - If the question clearly needs vision (dress color, beard, objects, etc),
#   use the webcam tool result.
# - If it is normal chat, answer directly.
# - Speak naturally, friendly, and human-like.
# """

# VISUAL_KEYWORDS = [
#     "look at", "see", "photo", "picture", "image", "camera", "webcam",
#     "what am i wearing", "dress", "shirt", "colour", "color",
#     "what am i holding", "in my hand", "holding",
#     "beard", "hair", "face", "behind me", "on my desk"
# ]



# def needs_vision(text: str) -> bool:
#     text = text.lower()
#     return any(k in text for k in VISUAL_KEYWORDS)


# # ===================== MAIN FUNCTION =====================

# # def ask_agent(user_query: str) -> str:
# #     """
# #     - Uses Groq LLaMA-3 for normal chat
# #     - Uses Groq Vision tool ONLY when needed
# #     """

# #     # 1️⃣ Vision question → webcam tool
# #     if needs_vision(user_query):
# #         return analyze_image_with_query(user_query)

# #     # 2️⃣ Normal text chat → Groq LLaMA-3
# #     completion = client.chat.completions.create(
# #         model=TEXT_MODEL,
# #         messages=[
# #             {"role": "system", "content": SYSTEM_PROMPT},
# #             {"role": "user", "content": user_query},
# #         ],
# #         temperature=0.7,
# #         max_tokens=512,
# #     )

# #     return completion.choices[0].message.content
# def ask_agent(user_query: str) -> str:
#     # 1️⃣ Vision question → webcam tool
#     if needs_vision(user_query):
#         return analyze_image_with_query.invoke(
#             {"query": user_query}
#         )

#     # 2️⃣ Normal text chat → Groq LLaMA-3
#     completion = client.chat.completions.create(
#         model=TEXT_MODEL,
#         messages=[
#             {"role": "system", "content": SYSTEM_PROMPT},
#             {"role": "user", "content": user_query},
#         ],
#         temperature=0.7,
#         max_tokens=512,
#     )

#     return completion.choices[0].message.content
# import time
# _last_vision_time = 0

# def ask_agent(user_query: str, chat_memory=None) -> str:
#     global _last_vision_time

#     if needs_vision(user_query):
#         if time.time() - _last_vision_time < 2:
#             return "📸 Give me a second… adjusting my camera 👀"

#         _last_vision_time = time.time()
#         return analyze_image_with_query.invoke({"query": user_query})




# # ===================== TEST =====================

# if __name__ == "__main__":
#     print(ask_agent("What is artificial intelligence?"))


# ai_agent.py – FINAL (Vision Working + Dora Style)

import os
import env_loader  # loads .env

from groq import Groq
from tools import analyze_image_with_query

# ===================== CONFIG =====================

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
if not GROQ_API_KEY:
    raise RuntimeError("GROQ_API_KEY not found in environment")

client = Groq(api_key=GROQ_API_KEY)

TEXT_MODEL = "llama-3.1-8b-instant"

SYSTEM_PROMPT = """
You are Dora — a witty, clever, friendly AI assistant.

Rules:
- If the question needs vision (environment, clothes, objects, people),
  look through the webcam and answer naturally.
- If not, reply normally using text AI.
- Never mention tools or cameras explicitly.
- Sound human, fun, and confident.
"""

# 🔍 Vision keyword router
VISUAL_KEYWORDS = [
    "see", "look", "image", "photo", "picture", "camera", "webcam",
    "around me", "environment", "surroundings", "room",
    "behind me", "in front of me", "near me",
    "dress", "shirt", "color", "colour",
    "beard", "hair", "face",
    "table", "desk", "object", "things"
]


def needs_vision(text: str) -> bool:
    text = text.lower()
    return any(k in text for k in VISUAL_KEYWORDS)


# ===================== MAIN AGENT =====================

def ask_agent(user_query: str) -> str:
    """
    Dora AI Agent:
    - Uses webcam ONLY when environment/vision is needed
    - Uses text LLM otherwise
    """

    # 🟢 VISION PATH (Environment questions)
    if needs_vision(user_query):
        try:
            return analyze_image_with_query.invoke(
                {"query": user_query}
            )
        except Exception as e:
            return f"Hmm… I tried to look around, but something went wrong 😅 ({e})"

    # 🔵 NORMAL TEXT PATH
    completion = client.chat.completions.create(
        model=TEXT_MODEL,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_query},
        ],
        temperature=0.7,
        max_tokens=512,
    )

    return completion.choices[0].message.content
