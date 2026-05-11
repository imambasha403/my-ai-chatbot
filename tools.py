# import cv2
# import base64
# from dotenv import load_dotenv

# load_dotenv()

# def capture_image() -> str:
#     """
#     Captures one frame from the default webcam, resizes it,
#     encodes it as Base64 JPEG (raw string) and returns it.
#     """
#     for idx in range(4):
#         cap = cv2.VideoCapture(idx, cv2.CAP_DSHOW)
#         if cap.isOpened():
#             for _ in range(10):  # Warm up
#                 cap.read()
#             ret, frame = cap.read()
#             cap.release()
#             if not ret:
#                 continue
#             cv2.imwrite("sample.jpg", frame)  # Optional
#             ret, buf = cv2.imencode('.jpg', frame)
#             if ret:
                
#                 return base64.b64encode(buf).decode('utf-8')
#     raise RuntimeError("Could not open any webcam (tried indices 0-3)")
# capture_image()


# from groq import Groq

# def analyze_image_with_query(query: str) -> str:
#     """
#     Expects a string with 'query'.
#     Captures the image and sends the query and the image to
#     to Groq's vision chat API and returns the analysis.
#     """
#     img_b64 = capture_image()
#     model="meta-llama/llama-4-maverick-17b-128e-instruct"
    
#     if not query or not img_b64:
#         return "Error: both 'query' and 'image' fields required."

#     client=Groq()  
#     messages=[
#         {
#             "role": "user",
#             "content": [
#                 {
#                     "type": "text", 
#                     "text": query
#                 },
#                 {
#                     "type": "image_url",
#                     "image_url": {
#                         "url": f"data:image/jpeg;base64,{img_b64}",
#                     },
#                 },
#             ],
#         }]
#     chat_completion=client.chat.completions.create(
#         messages=messages,
#         model=model
#     )

#     return chat_completion.choices[0].message.content

# # query = "How many people do you see?"
# # print(analyze_image_with_query(query))
# tools.py
# import os
# import cv2
# import base64
# from dotenv import load_dotenv
# from groq import Groq
# from langchain.tools import tool

# load_dotenv()

# SAVE_DIR = "captured_images"
# os.makedirs(SAVE_DIR, exist_ok=True)
# LATEST_IMAGE_PATH = os.path.join(SAVE_DIR, "latest_image.jpg")


# def capture_image() -> str:
#     """
#     Capture one frame from webcam, overwrite latest_image.jpg,
#     and return Base64 JPEG.
#     """
#     for idx in range(4):
#         cap = cv2.VideoCapture(idx, cv2.CAP_DSHOW)
#         if not cap.isOpened():
#             continue

#         for _ in range(10):  # warm up
#             cap.read()

#         ret, frame = cap.read()
#         cap.release()
#         if not ret:
#             continue

#         cv2.imwrite(LATEST_IMAGE_PATH, frame)

#         ok, buf = cv2.imencode(".jpg", frame)
#         if not ok:
#             raise RuntimeError("Could not encode frame as JPEG")

#         return base64.b64encode(buf).decode("utf-8")

#     raise RuntimeError("Could not open any webcam (tried indices 0–3)")


# @tool
# def analyze_image_with_query(query: str) -> str:
#     """
#     Use the WEBCAM to capture a fresh photo and send it with the text query
#     to Groq's vision model. ONLY use this tool for questions that
#     require seeing the user or the surroundings (color of dress, beard, etc.).
#     """
#     if not query:
#         return "Error: 'query' text is required."

#     try:
#         img_b64 = capture_image()
#     except Exception as e:
#         return f"Error while capturing image: {e}"

#     client = Groq()
#     model = "meta-llama/llama-4-maverick-17b-128e-instruct"
#     # client=Groq(api_key=GROQ_API_KEY)
#     # model="meta-llama/llama-4-maverick-17b-128e-instruct"
#     messages = [
#         {
#             "role": "user",
#             "content": [
#                 {"type": "text", "text": query},
#                 {
#                     "type": "image_url",
#                     "image_url": {"url": f"data:image/jpeg;base64,{img_b64}"},
#                 },
#             ],
#         }
#     ]

#     try:
#         chat_completion = client.chat.completions.create(
#             messages=messages, model=model
#         )
#     except Exception as e:
#         return f"Error from Groq vision model: {e}"

#     return chat_completion.choices[0].message.content


# # tools.py
# import os
# import cv2
# from langchain.tools import tool

# # Folder where images will be saved
# SAVE_DIR = "captured_images"
# os.makedirs(SAVE_DIR, exist_ok=True)

# # Single fixed path (will be overwritten every time)
# LATEST_IMAGE_PATH = os.path.join(SAVE_DIR, "latest_image.jpg")


# @tool
# def analyze_image_with_query(query: str) -> str:
#     """
#     Capture a single image from the webcam and save/overwrite it as
#     captured_images/latest_image.jpg.

#     This function is called only for vision-type questions.
#     """
#     # For Windows 11, CAP_DSHOW helps avoid some camera issues
#     cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

#     if not cap.isOpened():
#         return "I tried to use your webcam, but couldn't access it."

#     ret, frame = cap.read()
#     cap.release()

#     if not ret:
#         return "I tried to take a picture, but couldn't capture a frame."

#     # Overwrite same file every time
#     cv2.imwrite(LATEST_IMAGE_PATH, frame)

#     return (
#         f"I captured a new photo for your question: '{query}'. "
#         f"It's saved as {LATEST_IMAGE_PATH} (this file is always the latest image)."
#     )

import os
import cv2
import base64

import env_loader  # 👈 load .env once
from groq import Groq
from langchain.tools import tool

SAVE_DIR = "captured_images"
os.makedirs(SAVE_DIR, exist_ok=True)
LATEST_IMAGE_PATH = os.path.join(SAVE_DIR, "latest_image.jpg")

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
if not GROQ_API_KEY:
    raise RuntimeError("GROQ_API_KEY not found in environment")


# def capture_image() -> str:
#     """
#     Capture one frame from webcam, overwrite latest_image.jpg,
#     and return Base64 JPEG.
#     """
#     for idx in range(4):
#         cap = cv2.VideoCapture(idx, cv2.CAP_DSHOW)
#         if not cap.isOpened():
#             continue

#         for _ in range(10):  # warm up
#             cap.read()

#         ret, frame = cap.read()
#         cap.release()
#         if not ret:
#             continue

#         cv2.imwrite(LATEST_IMAGE_PATH, frame)

#         ok, buf = cv2.imencode(".jpg", frame)
#         if not ok:
#             raise RuntimeError("Could not encode frame as JPEG")

#         return base64.b64encode(buf).decode("utf-8")

#     raise RuntimeError("Could not open any webcam (tried indices 0–3)")
# def capture_image() -> str:
#     """
#     Capture ONE clean frame from webcam using DirectShow only.
#     Release camera immediately to allow multiple vision queries.
#     """
#     for idx in range(3):
#         cap = cv2.VideoCapture(idx, cv2.CAP_DSHOW)

#         if not cap.isOpened():
#             continue

#         # Reduce latency & MSMF bugs
#         cap.set(cv2.CAP_PROP_BUFFERSIZE, 1)

#         # Warm-up
#         for _ in range(5):
#             cap.read()

#         ret, frame = cap.read()
#         cap.release()  # 🔑 VERY IMPORTANT

#         if not ret or frame is None:
#             continue

#         cv2.imwrite(LATEST_IMAGE_PATH, frame)

#         ok, buf = cv2.imencode(".jpg", frame)
#         if not ok:
#             raise RuntimeError("Could not encode frame")

#         return base64.b64encode(buf).decode("utf-8")

#     raise RuntimeError("Webcam not accessible")



# @tool
# def analyze_image_with_query(query: str) -> str:
#     """
#     Use the WEBCAM to capture a fresh photo and send it with the text query
#     to Groq's vision model. ONLY use this tool for questions that
#     require seeing the user or the surroundings (color of dress, beard, etc.).
#     """
#     if not query:
#         return "Error: 'query' text is required."

#     try:
#         img_b64 = capture_image()
#     except Exception as e:
#         return f"Error while capturing image: {e}"

#     client = Groq(api_key=GROQ_API_KEY)
#     model = "meta-llama/llama-4-maverick-17b-128e-instruct"

#     messages = [
#         {
#             "role": "user",
#             "content": [
#                 {"type": "text", "text": query},
#                 {
#                     "type": "image_url",
#                     "image_url": {"url": f"data:image/jpeg;base64,{img_b64}"},
#                 },
#             ],
#         }
#     ]

#     try:
#         chat_completion = client.chat.completions.create(
#             messages=messages, model=model
#         )
#     except Exception as e:
#         return f"Error from Groq vision model: {e}"

#     return chat_completion.choices[0].message.content
    

# tools.py – FINAL (Webcam + Groq Vision)

import os
import cv2
import base64

import env_loader  # loads .env
from groq import Groq
from langchain.tools import tool

# ===================== CONFIG =====================

SAVE_DIR = "captured_images"
os.makedirs(SAVE_DIR, exist_ok=True)
LATEST_IMAGE_PATH = os.path.join(SAVE_DIR, "latest_image.jpg")

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
if not GROQ_API_KEY:
    raise RuntimeError("GROQ_API_KEY not found in environment")

VISION_MODEL = "meta-llama/llama-4-maverick-17b-128e-instruct"


# ===================== WEBCAM CAPTURE =====================

def capture_image() -> str:
    """
    Capture one webcam frame and return Base64 JPEG
    """
    for idx in range(4):  # try multiple cameras
        cap = cv2.VideoCapture(idx, cv2.CAP_DSHOW)
        if not cap.isOpened():
            continue

        for _ in range(10):  # warm-up
            cap.read()

        ret, frame = cap.read()
        cap.release()

        if not ret:
            continue

        cv2.imwrite(LATEST_IMAGE_PATH, frame)

        ok, buf = cv2.imencode(".jpg", frame)
        if not ok:
            raise RuntimeError("Image encoding failed")

        return base64.b64encode(buf).decode("utf-8")

    raise RuntimeError("No webcam detected (indices 0–3)")


# ===================== VISION TOOL =====================

@tool
def analyze_image_with_query(query: str) -> str:
    """
    Dora Vision Tool:
    - Captures environment image
    - Sends to Groq Vision
    - Returns natural description
    """
    if not query:
        return "I need a question to understand what to look for 😊"

    try:
        img_b64 = capture_image()
    except Exception as e:
        return f"I couldn't access the camera 😔 ({e})"

    client = Groq(api_key=GROQ_API_KEY)

    messages = [
        {
            "role": "user",
            "content": [
                {"type": "text", "text": query},
                {
                    "type": "image_url",
                    "image_url": {
                        "url": f"data:image/jpeg;base64,{img_b64}"
                    },
                },
            ],
        }
    ]

    try:
        response = client.chat.completions.create(
            model=VISION_MODEL,
            messages=messages,
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"I saw something, but couldn't analyze it properly 😅 ({e})"
