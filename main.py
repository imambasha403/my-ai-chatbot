# # main.py – AI Chatbot with Voice, Vision & AI Image Generator

# import env_loader  # loads .env
# import os

# from speech_to_text import record_audio, transcribe_with_groq
# from ai_agent import ask_agent
# from text_to_speech import text_to_speech_with_gtts  # gTTS only

# import gradio as gr
# import cv2

# # ---------- OpenAI for image generation ----------
# from openai import OpenAI
# import base64
# import io
# from PIL import Image

# audio_filepath = "audio_question.mp3"

# # Create OpenAI client from env
# OPENAI_KEY = os.getenv("OPENAI_API_KEY")
# client = OpenAI(api_key=OPENAI_KEY) if OPENAI_KEY else None


# # ===================== TEXT TURN (TYPE MESSAGE) =====================

# def text_turn(user_message, chat_history):
#     """
#     Text interaction:
#     - User types message
#     - ask_agent() gives reply
#     - Reply is spoken with gTTS
#     """
#     if chat_history is None:
#         chat_history = []

#     if not user_message or not user_message.strip():
#         return chat_history, chat_history, ""

#     chat_history.append({"role": "user", "content": user_message})

#     try:
#         bot_text = ask_agent(user_query=user_message)
#     except Exception as e:
#         bot_text = f"Oops, I ran into an error: {e}"

#     chat_history.append({"role": "assistant", "content": bot_text})

#     try:
#         text_to_speech_with_gtts(
#             input_text=bot_text,
#             output_filepath="final.mp3",
#         )
#     except Exception as e:
#         chat_history.append(
#             {"role": "system", "content": f"(Could not play audio: {e})"}
#         )

#     return chat_history, chat_history, ""


# # ===================== VOICE TURN (ONE INTERACTION) =====================

# def voice_turn(chat_history):
#     """
#     Voice interaction:
#     - Record from mic
#     - Convert to text with Groq
#     - ask_agent() reply
#     - Speak reply with gTTS
#     """
#     if chat_history is None:
#         chat_history = []

#     try:
#         print("🎧 AI Chatbot is listening...")
#         print("🎤 Start speaking...")
#         record_audio(file_path=audio_filepath)

#         user_input = transcribe_with_groq(audio_filepath)

#         if not user_input:
#             msg = "I didn't catch that, please try again."
#             print("❗", msg)
#             chat_history.append({"role": "system", "content": msg})
#             return chat_history, chat_history

#         print(f"\n🧑 You: {user_input}")
#         chat_history.append({"role": "user", "content": user_input})

#         if "goodbye" in user_input.lower():
#             bot_text = "Bye bye, see you later!"
#         else:
#             bot_text = ask_agent(user_query=user_input)
#             print(f"🤖 AI Chatbot: {bot_text}\n")

#             text_to_speech_with_gtts(
#                 input_text=bot_text,
#                 output_filepath="final.mp3",
#             )

#         chat_history.append({"role": "assistant", "content": bot_text})

#     except Exception as e:
#         err_msg = f"Error during voice interaction: {e}"
#         print("💥", err_msg)
#         chat_history.append({"role": "system", "content": err_msg})

#     return chat_history, chat_history


# # ===================== AI IMAGE GENERATOR =====================

# def generate_image_from_prompt(prompt: str):
#     """
#     Use OpenAI 'gpt-image-1' to generate an image for the prompt.
#     Returns a PIL Image or None.
#     """
#     prompt = (prompt or "").strip()
#     if not prompt:
#         return None, "⚠️ Please enter a description."

#     if client is None:
#         return (
#             None,
#             "⚠️ OPENAI_API_KEY is not set.\n"
#             "Add it to your .env file like:\n"
#             "OPENAI_API_KEY=sk-xxxxxxxxxxxxxxxx",
#         )

#     try:
#         response = client.images.generate(
#             model="gpt-image-1",
#             prompt=prompt,
#             size="1024x1024",
#             n=1,
#         )

#         b64_data = response.data[0].b64_json
#         image_bytes = base64.b64decode(b64_data)
#         img = Image.open(io.BytesIO(image_bytes)).convert("RGB")
#         status = f"✅ Image generated for: _{prompt}_"
#         return img, status

#     except Exception as e:
#         print("Image generation error:", e)
#         return None, f"❌ Could not generate image.\nError: {e}"


# def image_generator_ui(prompt: str):
#     """Wrapper function used by Gradio."""
#     return generate_image_from_prompt(prompt)


# # ===================== WEBCAM HELPERS (FOR VISION) =====================

# camera = None
# is_running = False
# last_frame = None


# def initialize_camera():
#     """Initialize the camera with optimized settings."""
#     global camera
#     if camera is None:
#         camera = cv2.VideoCapture(0)
#         if camera.isOpened():
#             camera.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
#             camera.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
#             camera.set(cv2.CAP_PROP_FPS, 30)
#             camera.set(cv2.CAP_PROP_BUFFERSIZE, 1)
#     return camera is not None and camera.isOpened()


# def start_webcam():
#     """Start the webcam feed."""
#     global is_running, last_frame
#     is_running = True
#     if not initialize_camera():
#         return None

#     ret, frame = camera.read()
#     if ret and frame is not None:
#         frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
#         last_frame = frame
#         return frame
#     return last_frame


# def stop_webcam():
#     """Stop the webcam feed."""
#     global is_running, camera
#     is_running = False
#     if camera is not None:
#         camera.release()
#         camera = None
#     return None


# def get_webcam_frame():
#     """Get current webcam frame with optimized performance."""
#     global camera, is_running, last_frame

#     if not is_running or camera is None:
#         return last_frame

#     if camera.get(cv2.CAP_PROP_BUFFERSIZE) > 1:
#         for _ in range(int(camera.get(cv2.CAP_PROP_BUFFERSIZE)) - 1):
#             camera.read()

#     ret, frame = camera.read()
#     if ret and frame is not None:
#         frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
#         last_frame = frame
#         return frame
#     return last_frame


# # ===================== GRADIO UI =====================

# with gr.Blocks() as demo:
#     gr.Markdown(
#         "<h1 style='color: orange; text-align: center; font-size: 3em;'>"
#         " 👧🏼 AI Chatbot – Voice, Vision & Image Generator</h1>"
#     )

#     with gr.Tabs():
#         # -------- TAB 1: Chatbot --------
#         with gr.Tab("Chatbot"):
#             with gr.Row():
#                 # Left: webcam
#                 with gr.Column(scale=1):
#                     gr.Markdown("### Webcam Feed (for vision questions)")

#                     with gr.Row():
#                         start_btn = gr.Button("Start Camera", variant="primary")
#                         stop_btn = gr.Button("Stop Camera", variant="secondary")

#                     webcam_output = gr.Image(
#                         label="Live Feed",
#                         streaming=True,
#                         show_label=False,
#                         width=640,
#                         height=480,
#                     )

#                     webcam_timer = gr.Timer(0.033)  # ~30 FPS

#                 # Right: chat
#                 with gr.Column(scale=1):
#                     gr.Markdown("### Chat Interface")

#                     chatbot = gr.Chatbot(
#                         label="Conversation",
#                         height=400,
#                         show_label=False,
#                     )

#                     chat_state = gr.State([])

#                     user_input = gr.Textbox(
#                         label="Type your message",
#                         placeholder=(
#                             "Ask me anything… e.g. "
#                             "'What color dress am I wearing?' "
#                             "or 'Tell me about my college'"
#                         ),
#                         lines=2,
#                     )

#                     with gr.Row():
#                         send_btn = gr.Button("Send", variant="primary")
#                         voice_btn = gr.Button(
#                             "🎙️ Start Voice Turn", variant="secondary"
#                         )
#                         clear_btn = gr.Button("Clear Chat")

#                     gr.Markdown(
#                         "*Tip: For vision questions, keep the camera ON. "
#                         "For quick talking, use the 🎙️ button.*"
#                     )

#             # Webcam events
#             start_btn.click(fn=start_webcam, outputs=webcam_output)
#             stop_btn.click(fn=stop_webcam, outputs=webcam_output)
#             webcam_timer.tick(
#                 fn=get_webcam_frame,
#                 outputs=webcam_output,
#                 show_progress=False,
#             )

#             # Text chat
#             user_input.submit(
#                 fn=text_turn,
#                 inputs=[user_input, chat_state],
#                 outputs=[chatbot, chat_state, user_input],
#             )

#             send_btn.click(
#                 fn=text_turn,
#                 inputs=[user_input, chat_state],
#                 outputs=[chatbot, chat_state, user_input],
#             )

#             # Voice chat
#             voice_btn.click(
#                 fn=voice_turn,
#                 inputs=chat_state,
#                 outputs=[chatbot, chat_state],
#             )

#             # Clear chat
#             clear_btn.click(
#                 fn=lambda: ([], []),
#                 outputs=[chatbot, chat_state],
#             )

#         # -------- TAB 2: Image Generator --------
#         with gr.Tab("Image Generator"):
#             gr.Markdown(
#                 "### Generate AI Images from Text\n"
#                 "➡️ Type anything (tourist places, colleges, personal ideas, etc.)\n"
#                 "   and I’ll generate a related image.\n\n"
#                 "**Note:** Images appear ONLY in this tab, not in the chat."
#             )

#             img_prompt = gr.Textbox(
#                 label="Image Description",
#                 placeholder=(
#                     "Examples:\n"
#                     "- Beautiful tourist place with mountains and lake\n"
#                     "- My college campus in the evening\n"
#                     "- Taj Mahal at sunset"
#                 ),
#                 lines=3,
#             )

#             generate_img_btn = gr.Button("Generate Image", variant="primary")

#             img_output = gr.Image(
#                 label="Generated Image",
#                 height=512,
#             )

#             img_status = gr.Markdown()

#             generate_img_btn.click(
#                 fn=image_generator_ui,
#                 inputs=img_prompt,
#                 outputs=[img_output, img_status],
#             )


# # ===================== LAUNCH APP =====================

# if __name__ == "__main__":
#     demo.launch(
#         server_name="0.0.0.0",
#         server_port=7861,  # change if needed
#         share=False,
#         debug=True,
#     )



# main.py – AI Chatbot with Voice, Vision & Real Image Generator (Pexels API)
#working

# import env_loader  # loads .env
# import os

# from speech_to_text import record_audio, transcribe_with_groq
# from ai_agent import ask_agent
# from text_to_speech import text_to_speech_with_gtts  # gTTS only

# import gradio as gr
# import cv2

# from PIL import Image
# import requests
# import io

# audio_filepath = "audio_question.mp3"

# # ========= PEXELS (FREE REAL PHOTO API) =========
# PEXELS_API_KEY = os.getenv("PEXELS_API_KEY")
# PEXELS_URL = "https://api.pexels.com/v1/search"


# # ============= HELPER: CLEAN PROMPT FOR IMAGE QUERY =============

# def clean_prompt_for_image(prompt: str) -> str:
#     """
#     Remove helper words like 'give images of', 'show', etc.,
#     so the API uses mainly the place/college description.
#     """
#     if not prompt:
#         return "college campus"

#     text = prompt.strip()
#     lower = text.lower()

#     prefixes = [
#         "give images of",
#         "give image of",
#         "show images of",
#         "show image of",
#         "show me images of",
#         "show me image of",
#         "generate image of",
#         "generate images of",
#         "create image of",
#         "create images of",
#         "give photos of",
#         "show photos of",
#         "give picture of",
#         "show picture of",
#         "give images",
#         "show images",
#         "show me",
#         "give me",
#     ]

#     for p in prefixes:
#         if lower.startswith(p):
#             text = text[len(p):].strip(" ,.-?")
#             break

#     if not text:
#         text = prompt.strip()

#     return text


# # ===================== REAL IMAGE GENERATOR (PEXELS) =====================

# def fetch_real_image_from_pexels(topic: str):
#     """
#     Use Pexels API to fetch a real photo related to the topic.
#     Returns (PIL Image or None, status_text).
#     """
#     if not PEXELS_API_KEY:
#         return None, "⚠️ PEXELS_API_KEY is not set in .env"

#     query = clean_prompt_for_image(topic)
#     headers = {"Authorization": PEXELS_API_KEY}
#     params = {"query": query, "per_page": 1}

#     try:
#         print(f"DEBUG: Calling Pexels with query: {query}")
#         resp = requests.get(PEXELS_URL, headers=headers, params=params)

#         if resp.status_code != 200:
#             print("Pexels API error:", resp.status_code, resp.text)
#             return None, f"❌ Pexels API error: {resp.status_code}"

#         data = resp.json()
#         photos = data.get("photos", [])
#         if not photos:
#             return None, "❌ No images found for this topic."

#         image_url = photos[0]["src"]["large"]
#         img_resp = requests.get(image_url)
#         img = Image.open(io.BytesIO(img_resp.content)).convert("RGB")

#         status = (
#             f"📷 Real photo fetched from Pexels for: _{query}_\n"
#             "_Note: This may be a similar place/college, not exact._"
#         )
#         return img, status

#     except Exception as e:
#         print("Pexels request failed:", e)
#         return None, f"❌ Failed to fetch image: {e}"


# def generate_image_from_prompt(prompt: str):
#     """
#     Wrapper used by both Chatbot & Image Generator tab.
#     Returns (PIL Image or None, status_text).
#     """
#     prompt = (prompt or "").strip()
#     if not prompt:
#         return None, "⚠️ Please enter a description."

#     return fetch_real_image_from_pexels(prompt)


# def image_generator_ui(prompt: str):
#     return generate_image_from_prompt(prompt)


# def message_wants_image(message: str) -> bool:
#     """
#     Decide if the user is asking for an image (especially about colleges/places).
#     """
#     if not message:
#         return False

#     text = message.lower()

#     image_words = [
#         "image", "images", "photo", "photos", "picture", "pictures", "pic", "pics"
#     ]
#     place_words = [
#         "college", "campus", "school", "university", "tourist", "place",
#         "temple", "beach", "mountain", "park", "city"
#     ]

#     if any(w in text for w in image_words):
#         return True

#     if any(pw in text for pw in place_words) and any(
#         x in text for x in ["show", "give", "generate", "create", "see", "images of"]
#     ):
#         return True

#     return False


# # ===================== TEXT TURN (TYPE MESSAGE) =====================

# def text_turn(user_message, chat_history):
#     if chat_history is None:
#         chat_history = []

#     if not user_message or not user_message.strip():
#         return chat_history, chat_history, "", None

#     chat_history.append({"role": "user", "content": user_message})

#     img = None
#     bot_text = ""

#     wants_img = message_wants_image(user_message)
#     print("DEBUG: message_wants_image =", wants_img, "for:", user_message)

#     if wants_img:
#         img, status = generate_image_from_prompt(user_message)
#         bot_text = status
#     else:
#         try:
#             bot_text = ask_agent(user_query=user_message)
#         except Exception as e:
#             bot_text = f"Oops, I ran into an error: {e}"

#     chat_history.append({"role": "assistant", "content": bot_text})

#     try:
#         text_to_speech_with_gtts(
#             input_text=bot_text,
#             output_filepath="final.mp3",
#         )
#     except Exception as e:
#         chat_history.append(
#             {"role": "system", "content": f"(Could not play audio: {e})"}
#         )

#     return chat_history, chat_history, "", img


# # ===================== VOICE TURN (ONE INTERACTION) =====================

# def voice_turn(chat_history):
#     if chat_history is None:
#         chat_history = []

#     try:
#         print("🎧 AI Chatbot is listening...")
#         print("🎤 Start speaking...")
#         record_audio(file_path=audio_filepath)

#         user_input = transcribe_with_groq(audio_filepath)

#         if not user_input:
#             msg = "I didn't catch that, please try again."
#             print("❗", msg)
#             chat_history.append({"role": "system", "content": msg})
#             return chat_history, chat_history, None

#         print(f"\n🧑 You: {user_input}")
#         chat_history.append({"role": "user", "content": user_input})

#         bot_text = ask_agent(user_query=user_input)
#         print(f"🤖 AI Chatbot: {bot_text}\n")

#         text_to_speech_with_gtts(
#             input_text=bot_text,
#             output_filepath="final.mp3",
#         )

#         chat_history.append({"role": "assistant", "content": bot_text})

#     except Exception as e:
#         err_msg = f"Error during voice interaction: {e}"
#         print("💥", err_msg)
#         chat_history.append({"role": "system", "content": err_msg})

#     return chat_history, chat_history, None


# # ===================== WEBCAM HELPERS =====================

# camera = None
# is_running = False
# last_frame = None


# def initialize_camera():
#     global camera
#     if camera is None:
#         camera = cv2.VideoCapture(0)
#         if camera.isOpened():
#             camera.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
#             camera.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
#             camera.set(cv2.CAP_PROP_FPS, 30)
#             camera.set(cv2.CAP_PROP_BUFFERSIZE, 1)
#     return camera is not None and camera.isOpened()


# def start_webcam():
#     global is_running, last_frame
#     is_running = True
#     if not initialize_camera():
#         return None

#     ret, frame = camera.read()
#     if ret and frame is not None:
#         frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
#         last_frame = frame
#         return frame
#     return last_frame


# def stop_webcam():
#     global is_running, camera
#     is_running = False
#     if camera is not None:
#         camera.release()
#         camera = None
#     return None


# def get_webcam_frame():
#     global camera, is_running, last_frame

#     if not is_running or camera is None:
#         return last_frame

#     if camera.get(cv2.CAP_PROP_BUFFERSIZE) > 1:
#         for _ in range(int(camera.get(cv2.CAP_PROP_BUFFERSIZE)) - 1):
#             camera.read()

#     ret, frame = camera.read()
#     if ret and frame is not None:
#         frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
#         last_frame = frame
#         return frame
#     return last_frame


# # ===================== GRADIO UI =====================

# with gr.Blocks() as demo:
#     gr.Markdown(
#         "<h1 style='color: orange; text-align: center; font-size: 3em;'>"
#         " 👧🏼 AI Chatbot – Voice, Vision & Real Image Generator</h1>"
#     )

#     with gr.Tabs():
#         # -------- TAB 1: Chatbot --------
#         with gr.Tab("Chatbot"):
#             with gr.Row():
#                 # Left: webcam
#                 with gr.Column(scale=1):
#                     gr.Markdown("### Webcam Feed (for vision questions)")

#                     with gr.Row():
#                         start_btn = gr.Button("Start Camera", variant="primary")
#                         stop_btn = gr.Button("Stop Camera", variant="secondary")

#                     webcam_output = gr.Image(
#                         label="Live Feed",
#                         streaming=True,
#                         show_label=False,
#                         width=640,
#                         height=480,
#                     )

#                     webcam_timer = gr.Timer(0.033)

#                 # Right: chat + image
#                 with gr.Column(scale=1):
#                     gr.Markdown("### Chat Interface")

#                     chatbot = gr.Chatbot(
#                         label="Conversation",
#                         height=400,
#                         show_label=False,
#                     )

#                     chat_state = gr.State([])

#                     user_input = gr.Textbox(
#                         label="Type your message",
#                         placeholder=(
#                             "Examples:\n"
#                             "- 'Tell me about AMC Engineering College Bangalore'\n"
#                             "- 'Give images of AMC Engineering College Bangalore'\n"
#                             "- 'Show a beautiful tourist place with mountains and lake'"
#                         ),
#                         lines=3,
#                     )

#                     with gr.Row():
#                         send_btn = gr.Button("Send", variant="primary")
#                         voice_btn = gr.Button(
#                             "🎙️ Start Voice Turn", variant="secondary"
#                         )
#                         clear_btn = gr.Button("Clear Chat")

#                     chat_image_output = gr.Image(
#                         label="Image generated from chat (if any)",
#                         height=256,
#                     )

#                     gr.Markdown(
#                         "*When you ask for images/photos of a college/place, "
#                         "I'll fetch a **real photo** from Pexels.*"
#                     )

#             start_btn.click(fn=start_webcam, outputs=webcam_output)
#             stop_btn.click(fn=stop_webcam, outputs=webcam_output)
#             webcam_timer.tick(
#                 fn=get_webcam_frame,
#                 outputs=webcam_output,
#                 show_progress=False,
#             )

#             user_input.submit(
#                 fn=text_turn,
#                 inputs=[user_input, chat_state],
#                 outputs=[chatbot, chat_state, user_input, chat_image_output],
#             )

#             send_btn.click(
#                 fn=text_turn,
#                 inputs=[user_input, chat_state],
#                 outputs=[chatbot, chat_state, user_input, chat_image_output],
#             )

#             voice_btn.click(
#                 fn=voice_turn,
#                 inputs=chat_state,
#                 outputs=[chatbot, chat_state, chat_image_output],
#             )

#             clear_btn.click(
#                 fn=lambda: ([], [], None),
#                 outputs=[chatbot, chat_state, chat_image_output],
#             )

#         # -------- TAB 2: Image Generator (manual) --------
#         with gr.Tab("Image Generator"):
#             gr.Markdown(
#                 "### Generate Real Images from Text (Pexels)\n"
#                 "Enter any place/college/tourist topic."
#             )

#             img_prompt = gr.Textbox(
#                 label="Image Description",
#                 placeholder=(
#                     "Examples:\n"
#                     "- AMC Engineering College Bangalore campus\n"
#                     "- Beautiful tourist place with mountains and lake\n"
#                     "- Night city skyline with lights"
#                 ),
#                 lines=3,
#             )

#             generate_img_btn = gr.Button("Generate Image", variant="primary")

#             img_output = gr.Image(
#                 label="Generated Image",
#                 height=512,
#             )

#             img_status = gr.Markdown()

#             generate_img_btn.click(
#                 fn=image_generator_ui,
#                 inputs=img_prompt,
#                 outputs=[img_output, img_status],
#             )


# if __name__ == "__main__":
#     demo.launch(
#         server_name="0.0.0.0",
#         server_port=7861,
#         share=False,
#         debug=True,
#     )  
#     #final



# main.py – AI Chatbot with Voice, Vision & Real Image Generator (Pexels API)
# + Google Maps location & directions (text + voice)

# import env_loader  # loads .env
# import os

# from speech_to_text import record_audio, transcribe_with_groq
# from ai_agent import ask_agent
# from text_to_speech import text_to_speech_with_gtts  # gTTS only

# import gradio as gr
# import cv2

# from PIL import Image
# import requests
# import io
# import urllib.parse   # NEW: for Google Maps URLs
# import re             # NEW: for simple place extraction

# audio_filepath = "audio_question.mp3"

# # ========= PEXELS (FREE REAL PHOTO API) =========
# PEXELS_API_KEY = os.getenv("PEXELS_API_KEY")
# PEXELS_URL = "https://api.pexels.com/v1/search"


# # ============= HELPER: CLEAN PROMPT FOR IMAGE QUERY =============

# def clean_prompt_for_image(prompt: str) -> str:
#     """
#     Remove helper words like 'give images of', 'show', etc.,
#     so the API uses mainly the place/college description.
#     """
#     if not prompt:
#         return "college campus"

#     text = prompt.strip()
#     lower = text.lower()

#     prefixes = [
#         "give images of",
#         "give image of",
#         "show images of",
#         "show image of",
#         "show me images of",
#         "show me image of",
#         "generate image of",
#         "generate images of",
#         "create image of",
#         "create images of",
#         "give photos of",
#         "show photos of",
#         "give picture of",
#         "show picture of",
#         "give images",
#         "show images",
#         "show me",
#         "give me",
#     ]

#     for p in prefixes:
#         if lower.startswith(p):
#             text = text[len(p):].strip(" ,.-?")
#             break

#     if not text:
#         text = prompt.strip()

#     return text


# # ===================== REAL IMAGE GENERATOR (PEXELS) =====================

# def fetch_real_image_from_pexels(topic: str):
#     """
#     Use Pexels API to fetch a real photo related to the topic.
#     Returns (PIL Image or None, status_text).
#     """
#     if not PEXELS_API_KEY:
#         return None, "⚠️ PEXELS_API_KEY is not set in .env"

#     query = clean_prompt_for_image(topic)
#     headers = {"Authorization": PEXELS_API_KEY}
#     params = {"query": query, "per_page": 1}

#     try:
#         print(f"DEBUG: Calling Pexels with query: {query}")
#         resp = requests.get(PEXELS_URL, headers=headers, params=params)

#         if resp.status_code != 200:
#             print("Pexels API error:", resp.status_code, resp.text)
#             return None, f"❌ Pexels API error: {resp.status_code}"

#         data = resp.json()
#         photos = data.get("photos", [])
#         if not photos:
#             return None, "❌ No images found for this topic."

#         image_url = photos[0]["src"]["large"]
#         img_resp = requests.get(image_url)
#         img = Image.open(io.BytesIO(img_resp.content)).convert("RGB")

#         status = (
#             f"📷 Real photo fetched from Pexels for: _{query}_\n"
#             "_Note: This may be a similar place/college, not exact._"
#         )
#         return img, status

#     except Exception as e:
#         print("Pexels request failed:", e)
#         return None, f"❌ Failed to fetch image: {e}"


# def generate_image_from_prompt(prompt: str):
#     """
#     Wrapper used by both Chatbot & Image Generator tab.
#     Returns (PIL Image or None, status_text).
#     """
#     prompt = (prompt or "").strip()
#     if not prompt:
#         return None, "⚠️ Please enter a description."

#     return fetch_real_image_from_pexels(prompt)


# def image_generator_ui(prompt: str):
#     return generate_image_from_prompt(prompt)


# def message_wants_image(message: str) -> bool:
#     """
#     Decide if the user is asking for an image (especially about colleges/places).
#     """
#     if not message:
#         return False

#     text = message.lower()

#     image_words = [
#         "image", "images", "photo", "photos", "picture", "pictures", "pic", "pics"
#     ]
#     place_words = [
#         "college", "campus", "school", "university", "tourist", "place",
#         "temple", "beach", "mountain", "park", "city"
#     ]

#     if any(w in text for w in image_words):
#         return True

#     if any(pw in text for pw in place_words) and any(
#         x in text for x in ["show", "give", "generate", "create", "see", "images of"]
#     ):
#         return True

#     return False


# # ===================== LOCATION / GOOGLE MAPS HELPERS =====================

# def is_location_query(message: str) -> bool:
#     """
#     Detect if user is asking for location or directions.
#     Works for both text & voice input.
#     """
#     if not message:
#         return False

#     text = message.lower()

#     keywords = [
#         "location of",
#         "where is",
#         "where exactly is",
#         "map of",
#         "show on map",
#         "google map",
#         "google maps",
#         "direction to",
#         "directions to",
#         "how to reach",
#         "how to go to",
#         "how to go",
#         "route to",
#         "way to",
#     ]

#     return any(k in text for k in keywords)


# def extract_place_name_for_map(text: str) -> str:
#     """
#     Extract place/college name from a natural language query.
#     Example: 'where is amc engineering college bangalore'
#              -> 'Amc Engineering College Bangalore'
#     """
#     text = text.strip()

#     # Try to catch 'location of X', 'where is X', etc.
#     pattern = r"(?:location of|where is|where exactly is|directions to|direction to|how to reach|map of|way to|route to)\s+(.+)"
#     match = re.search(pattern, text, flags=re.IGNORECASE)
#     if match:
#         return match.group(1).strip().title()

#     return text.title()


# def build_google_maps_response(place_query: str) -> str:
#     """
#     Build a response string with Google Maps search + directions links.
#     """
#     place = extract_place_name_for_map(place_query)
#     encoded = urllib.parse.quote_plus(place)

#     maps_link = f"https://www.google.com/maps/search/?api=1&query={encoded}"
#     directions_link = f"https://www.google.com/maps/dir/?api=1&destination={encoded}"

#     response = (
#         f"📍 **Location: {place}**\n\n"
#         f"🔗 View on Google Maps:\n{maps_link}\n\n"
#         f"🧭 Get Directions (from your current location):\n{directions_link}\n\n"
#         "➡ Open these links in your browser or Google Maps app."
#     )
#     return response


# # ===================== TEXT TURN (TYPE MESSAGE) =====================

# def text_turn(user_message, chat_history):
#     if chat_history is None:
#         chat_history = []

#     if not user_message or not user_message.strip():
#         return chat_history, chat_history, "", None

#     chat_history.append({"role": "user", "content": user_message})

#     img = None

#     # 1️⃣ If user is asking for location / directions → reply with Google Maps links
#     if is_location_query(user_message):
#         bot_text = build_google_maps_response(user_message)
#     else:
#         # 2️⃣ Else, check if they want an image
#         wants_img = message_wants_image(user_message)
#         print("DEBUG: message_wants_image =", wants_img, "for:", user_message)

#         if wants_img:
#             img, status = generate_image_from_prompt(user_message)
#             bot_text = status
#         else:
#             # 3️⃣ Normal chatbot reply
#             try:
#                 bot_text = ask_agent(user_query=user_message)
#             except Exception as e:
#                 bot_text = f"Oops, I ran into an error: {e}"

#     chat_history.append({"role": "assistant", "content": bot_text})

#     # Voice feedback (TTS) for all replies, including map directions
#     try:
#         text_to_speech_with_gtts(
#             input_text=bot_text,
#             output_filepath="final.mp3",
#         )
#     except Exception as e:
#         chat_history.append(
#             {"role": "system", "content": f"(Could not play audio: {e})"}
#         )

#     return chat_history, chat_history, "", img


# # ===================== VOICE TURN (ONE INTERACTION) =====================

# def voice_turn(chat_history):
#     """
#     Voice interaction:
#     - Record from mic
#     - Convert to text with Groq
#     - If location query → Google Maps links
#     - Else normal ask_agent()
#     - Speak reply with gTTS
#     """
#     if chat_history is None:
#         chat_history = []

#     try:
#         print("🎧 AI Chatbot is listening...")
#         print("🎤 Start speaking...")
#         record_audio(file_path=audio_filepath)

#         user_input = transcribe_with_groq(audio_filepath)

#         if not user_input:
#             msg = "I didn't catch that, please try again."
#             print("❗", msg)
#             chat_history.append({"role": "system", "content": msg})
#             return chat_history, chat_history, None

#         print(f"\n🧑 You: {user_input}")
#         chat_history.append({"role": "user", "content": user_input})

#         # ✅ Location logic added for voice as well
#         if is_location_query(user_input):
#             bot_text = build_google_maps_response(user_input)
#         else:
#             bot_text = ask_agent(user_query=user_input)

#         print(f"🤖 AI Chatbot: {bot_text}\n")

#         text_to_speech_with_gtts(
#             input_text=bot_text,
#             output_filepath="final.mp3",
#         )

#         chat_history.append({"role": "assistant", "content": bot_text})

#     except Exception as e:
#         err_msg = f"Error during voice interaction: {e}"
#         print("💥", err_msg)
#         chat_history.append({"role": "system", "content": err_msg})

#     return chat_history, chat_history, None


# # ===================== WEBCAM HELPERS =====================

# camera = None
# is_running = False
# last_frame = None


# def initialize_camera():
#     global camera
#     if camera is None:
#         camera = cv2.VideoCapture(0)
#         if camera.isOpened():
#             camera.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
#             camera.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
#             camera.set(cv2.CAP_PROP_FPS, 30)
#             camera.set(cv2.CAP_PROP_BUFFERSIZE, 1)
#     return camera is not None and camera.isOpened()


# def start_webcam():
#     global is_running, last_frame
#     is_running = True
#     if not initialize_camera():
#         return None

#     ret, frame = camera.read()
#     if ret and frame is not None:
#         frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
#         last_frame = frame
#         return frame
#     return last_frame


# def stop_webcam():
#     global is_running, camera
#     is_running = False
#     if camera is not None:
#         camera.release()
#         camera = None
#     return None


# def get_webcam_frame():
#     global camera, is_running, last_frame

#     if not is_running or camera is None:
#         return last_frame

#     if camera.get(cv2.CAP_PROP_BUFFERSIZE) > 1:
#         for _ in range(int(camera.get(cv2.CAP_PROP_BUFFERSIZE)) - 1):
#             camera.read()

#     ret, frame = camera.read()
#     if ret and frame is not None:
#         frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
#         last_frame = frame
#         return frame
#     return last_frame


# # ===================== GRADIO UI =====================

# with gr.Blocks() as demo:
#     gr.Markdown(
#         "<h1 style='color: orange; text-align: center; font-size: 3em;'>"
#         " 👧🏼 AI Chatbot – Voice, Vision, Real Images & Maps</h1>"
#     )

#     with gr.Tabs():
#         # -------- TAB 1: Chatbot --------
#         with gr.Tab("Chatbot"):
#             with gr.Row():
#                 # Left: webcam
#                 with gr.Column(scale=1):
#                     gr.Markdown("### Webcam Feed (for vision questions)")

#                     with gr.Row():
#                         start_btn = gr.Button("Start Camera", variant="primary")
#                         stop_btn = gr.Button("Stop Camera", variant="secondary")

#                     webcam_output = gr.Image(
#                         label="Live Feed",
#                         streaming=True,
#                         show_label=False,
#                         width=640,
#                         height=480,
#                     )

#                     webcam_timer = gr.Timer(0.033)

#                 # Right: chat + image
#                 with gr.Column(scale=1):
#                     gr.Markdown("### Chat Interface")

#                     chatbot = gr.Chatbot(
#                         label="Conversation",
#                         height=400,
#                         show_label=False,
#                     )

#                     chat_state = gr.State([])

#                     user_input = gr.Textbox(
#                         label="Type your message",
#                         placeholder=(
#                             "Examples:\n"
#                             "- 'Tell me about AMC Engineering College Bangalore'\n"
#                             "- 'Give images of AMC Engineering College Bangalore'\n"
#                             "- 'Show a beautiful tourist place with mountains and lake'\n"
#                             "- 'Where is AMC Engineering College Bangalore'\n"
#                             "- 'Show location of Mysore Palace on map'\n"
#                             "- 'Direction to Cubbon Park in Bangalore'"
#                         ),
#                         lines=3,
#                     )

#                     with gr.Row():
#                         send_btn = gr.Button("Send", variant="primary")
#                         voice_btn = gr.Button(
#                             "🎙️ Start Voice Turn", variant="secondary"
#                         )
#                         clear_btn = gr.Button("Clear Chat")

#                     chat_image_output = gr.Image(
#                         label="Image generated from chat (if any)",
#                         height=256,
#                     )

#                     gr.Markdown(
#                         "*When you ask for **images/photos** of a college/place, "
#                         "I'll fetch a **real photo** from Pexels.\n"
#                         "When you ask for **location / directions**, I'll give **Google Maps links**.*"
#                     )

#             start_btn.click(fn=start_webcam, outputs=webcam_output)
#             stop_btn.click(fn=stop_webcam, outputs=webcam_output)
#             webcam_timer.tick(
#                 fn=get_webcam_frame,
#                 outputs=webcam_output,
#                 show_progress=False,
#             )

#             user_input.submit(
#                 fn=text_turn,
#                 inputs=[user_input, chat_state],
#                 outputs=[chatbot, chat_state, user_input, chat_image_output],
#             )

#             send_btn.click(
#                 fn=text_turn,
#                 inputs=[user_input, chat_state],
#                 outputs=[chatbot, chat_state, user_input, chat_image_output],
#             )

#             voice_btn.click(
#                 fn=voice_turn,
#                 inputs=chat_state,
#                 outputs=[chatbot, chat_state, chat_image_output],
#             )

#             clear_btn.click(
#                 fn=lambda: ([], [], None),
#                 outputs=[chatbot, chat_state, chat_image_output],
#             )

#         # -------- TAB 2: Image Generator (manual) --------
#         with gr.Tab("Image Generator"):
#             gr.Markdown(
#                 "### Generate Real Images from Text (Pexels)\n"
#                 "Enter any place/college/tourist topic."
#             )

#             img_prompt = gr.Textbox(
#                 label="Image Description",
#                 placeholder=(

#                     "Examples:\n"
#                     "- AMC Engineering College Bangalore campus\n"
#                     "- Beautiful tourist place with mountains and lake\n"
#                     "- Night city skyline with lights"
#                 ),
#                 lines=3,
#             )

#             generate_img_btn = gr.Button("Generate Image", variant="primary")

#             img_output = gr.Image(
#                 label="Generated Image",
#                 height=512,
#             )

#             img_status = gr.Markdown()

#             generate_img_btn.click(
#                 fn=image_generator_ui,
#                 inputs=img_prompt,
#                 outputs=[img_output, img_status],
#             )


# if __name__ == "__main__":
#     demo.launch(
#         server_name="0.0.0.0",
#         server_port=7861,
#         share=False,
#         debug=True,
#     )

# main.py – AI Chatbot with Voice, Vision & Real Image Generator (Pexels API)
# + Google Maps location & directions (text + voice)
# + Image Upload & Q&A (Groq Vision)

# import env_loader  # loads .env
# import os

# from speech_to_text import record_audio, transcribe_with_groq
# from ai_agent import ask_agent
# from text_to_speech import text_to_speech_with_gtts  # gTTS only

# import gradio as gr
# import cv2

# from PIL import Image
# import requests
# import io
# import urllib.parse   # for Google Maps URLs
# import re             # for simple place extraction

# from groq import Groq   # NEW: for image analysis
# import base64           # NEW: for encoding uploaded image

# audio_filepath = "audio_question.mp3"

# # ========= ENV KEYS =========
# PEXELS_API_KEY = os.getenv("PEXELS_API_KEY")
# PEXELS_URL = "https://api.pexels.com/v1/search"

# GROQ_API_KEY = os.getenv("GROQ_API_KEY")  # for uploaded image analysis


# # ============= HELPER: CLEAN PROMPT FOR IMAGE QUERY =============

# def clean_prompt_for_image(prompt: str) -> str:
#     """
#     Remove helper words like 'give images of', 'show', etc.,
#     so the API uses mainly the place/college description.
#     """
#     if not prompt:
#         return "college campus"

#     text = prompt.strip()
#     lower = text.lower()

#     prefixes = [
#         "give images of",
#         "give image of",
#         "show images of",
#         "show image of",
#         "show me images of",
#         "show me image of",
#         "generate image of",
#         "generate images of",
#         "create image of",
#         "create images of",
#         "give photos of",
#         "show photos of",
#         "give picture of",
#         "show picture of",
#         "give images",
#         "show images",
#         "show me",
#         "give me",
#     ]

#     for p in prefixes:
#         if lower.startswith(p):
#             text = text[len(p):].strip(" ,.-?")
#             break

#     if not text:
#         text = prompt.strip()

#     return text


# # ===================== REAL IMAGE GENERATOR (PEXELS) =====================

# def fetch_real_image_from_pexels(topic: str):
#     """
#     Use Pexels API to fetch a real photo related to the topic.
#     Returns (PIL Image or None, status_text).
#     """
#     if not PEXELS_API_KEY:
#         return None, "⚠️ PEXELS_API_KEY is not set in .env"

#     query = clean_prompt_for_image(topic)
#     headers = {"Authorization": PEXELS_API_KEY}
#     params = {"query": query, "per_page": 1}

#     try:
#         print(f"DEBUG: Calling Pexels with query: {query}")
#         resp = requests.get(PEXELS_URL, headers=headers, params=params)

#         if resp.status_code != 200:
#             print("Pexels API error:", resp.status_code, resp.text)
#             return None, f"❌ Pexels API error: {resp.status_code}"

#         data = resp.json()
#         photos = data.get("photos", [])
#         if not photos:
#             return None, "❌ No images found for this topic."

#         image_url = photos[0]["src"]["large"]
#         img_resp = requests.get(image_url)
#         img = Image.open(io.BytesIO(img_resp.content)).convert("RGB")

#         status = (
#             f"📷 Real photo fetched from Pexels for: _{query}_\n"
#             "_Note: This may be a similar place/college, not exact._"
#         )
#         return img, status

#     except Exception as e:
#         print("Pexels request failed:", e)
#         return None, f"❌ Failed to fetch image: {e}"


# def generate_image_from_prompt(prompt: str):
#     """
#     Wrapper used by both Chatbot & Image Generator tab.
#     Returns (PIL Image or None, status_text).
#     """
#     prompt = (prompt or "").strip()
#     if not prompt:
#         return None, "⚠️ Please enter a description."

#     return fetch_real_image_from_pexels(prompt)


# def image_generator_ui(prompt: str):
#     return generate_image_from_prompt(prompt)


# def message_wants_image(message: str) -> bool:
#     """
#     Decide if the user is asking for an image (especially about colleges/places).
#     """
#     if not message:
#         return False

#     text = message.lower()

#     image_words = [
#         "image", "images", "photo", "photos", "picture", "pictures", "pic", "pics"
#     ]
#     place_words = [
#         "college", "campus", "school", "university", "tourist", "place",
#         "temple", "beach", "mountain", "park", "city"
#     ]

#     if any(w in text for w in image_words):
#         return True

#     if any(pw in text for pw in place_words) and any(
#         x in text for x in ["show", "give", "generate", "create", "see", "images of"]
#     ):
#         return True

#     return False


# # ===================== LOCATION / GOOGLE MAPS HELPERS =====================

# def is_location_query(message: str) -> bool:
#     """
#     Detect if user is asking for location or directions.
#     Works for both text & voice input.
#     """
#     if not message:
#         return False

#     text = message.lower()

#     keywords = [
#         "location of",
#         "where is",
#         "where exactly is",
#         "map of",
#         "show on map",
#         "google map",
#         "google maps",
#         "direction to",
#         "directions to",
#         "how to reach",
#         "how to go to",
#         "how to go",
#         "route to",
#         "way to",
#     ]

#     return any(k in text for k in keywords)


# def extract_place_name_for_map(text: str) -> str:
#     """
#     Extract place/college name from a natural language query.
#     Example: 'where is amc engineering college bangalore'
#              -> 'Amc Engineering College Bangalore'
#     """
#     text = text.strip()

#     pattern = r"(?:location of|where is|where exactly is|directions to|direction to|how to reach|map of|way to|route to)\s+(.+)"
#     match = re.search(pattern, text, flags=re.IGNORECASE)
#     if match:
#         return match.group(1).strip().title()

#     return text.title()


# def build_google_maps_response(place_query: str) -> str:
#     """
#     Build a response string with Google Maps search + directions links.
#     """
#     place = extract_place_name_for_map(place_query)
#     encoded = urllib.parse.quote_plus(place)

#     maps_link = f"https://www.google.com/maps/search/?api=1&query={encoded}"
#     directions_link = f"https://www.google.com/maps/dir/?api=1&destination={encoded}"

#     response = (
#         f"📍 **Location: {place}**\n\n"
#         f"🔗 View on Google Maps:\n{maps_link}\n\n"
#         f"🧭 Get Directions (from your current location):\n{directions_link}\n\n"
#         "➡ Open these links in your browser or Google Maps app."
#     )
#     return response


# # ===================== IMAGE UPLOAD + Q&A (GROQ VISION) =====================

# def analyze_uploaded_image(uploaded_image, question: str) -> str:
#     """
#     Analyze an uploaded image with a user question using Groq vision model.
#     """
#     if uploaded_image is None:
#         return "⚠️ Please upload an image first."

#     if not question or not question.strip():
#         return "⚠️ Please type your question about the image."

#     if not GROQ_API_KEY:
#         return (
#             "⚠️ GROQ_API_KEY not set in .env.\n"
#             "Image Q&A needs your Groq API key."
#         )

#     try:
#         # Convert PIL image to base64 JPEG
#         buf = io.BytesIO()
#         uploaded_image = uploaded_image.convert("RGB")
#         uploaded_image.save(buf, format="JPEG")
#         img_b64 = base64.b64encode(buf.getvalue()).decode("utf-8")

#         client = Groq(api_key=GROQ_API_KEY)
#         model = "meta-llama/llama-4-maverick-17b-128e-instruct"

#         messages = [
#             {
#                 "role": "user",
#                 "content": [
#                     {"type": "text", "text": question},
#                     {
#                         "type": "image_url",
#                         "image_url": {
#                             "url": f"data:image/jpeg;base64,{img_b64}",
#                         },
#                     },
#                 ],
#             }
#         ]

#         chat_completion = client.chat.completions.create(
#             model=model,
#             messages=messages,
#         )

#         answer = chat_completion.choices[0].message.content
#         return f"🧠 **Image analysis result:**\n\n{answer}"

#     except Exception as e:
#         print("Error while analyzing uploaded image:", e)
#         return f"❌ Error while analyzing image: {e}"


# # ===================== TEXT TURN (TYPE MESSAGE) =====================

# def text_turn(user_message, chat_history):
#     if chat_history is None:
#         chat_history = []

#     if not user_message or not user_message.strip():
#         return chat_history, chat_history, "", None

#     chat_history.append({"role": "user", "content": user_message})

#     img = None

#     # 1️⃣ If user is asking for location / directions → reply with Google Maps links
#     if is_location_query(user_message):
#         bot_text = build_google_maps_response(user_message)
#     else:
#         # 2️⃣ Else, check if they want an image
#         wants_img = message_wants_image(user_message)
#         print("DEBUG: message_wants_image =", wants_img, "for:", user_message)

#         if wants_img:
#             img, status = generate_image_from_prompt(user_message)
#             bot_text = status
#         else:
#             # 3️⃣ Normal chatbot reply
#             try:
#                 bot_text = ask_agent(user_query=user_message)
#             except Exception as e:
#                 bot_text = f"Oops, I ran into an error: {e}"

#     chat_history.append({"role": "assistant", "content": bot_text})

#     # Voice feedback (TTS) for all replies, including map directions
#     try:
#         text_to_speech_with_gtts(
#             input_text=bot_text,
#             output_filepath="final.mp3",
#         )
#     except Exception as e:
#         chat_history.append(
#             {"role": "system", "content": f"(Could not play audio: {e})"}
#         )

#     return chat_history, chat_history, "", img


# # ===================== VOICE TURN (ONE INTERACTION) =====================

# def voice_turn(chat_history):
#     """
#     Voice interaction:
#     - Record from mic
#     - Convert to text with Groq
#     - If location query → Google Maps links
#     - Else normal ask_agent()
#     - Speak reply with gTTS
#     """
#     if chat_history is None:
#         chat_history = []

#     try:
#         print("🎧 AI Chatbot is listening...")
#         print("🎤 Start speaking...")
#         record_audio(file_path=audio_filepath)

#         user_input = transcribe_with_groq(audio_filepath)

#         if not user_input:
#             msg = "I didn't catch that, please try again."
#             print("❗", msg)
#             chat_history.append({"role": "system", "content": msg})
#             return chat_history, chat_history, None

#         print(f"\n🧑 You: {user_input}")
#         chat_history.append({"role": "user", "content": user_input})

#         # ✅ Location logic added for voice as well
#         if is_location_query(user_input):
#             bot_text = build_google_maps_response(user_input)
#         else:
#             bot_text = ask_agent(user_query=user_input)

#         print(f"🤖 AI Chatbot: {bot_text}\n")

#         text_to_speech_with_gtts(
#             input_text=bot_text,
#             output_filepath="final.mp3",
#         )

#         chat_history.append({"role": "assistant", "content": bot_text})

#     except Exception as e:
#         err_msg = f"Error during voice interaction: {e}"
#         print("💥", err_msg)
#         chat_history.append({"role": "system", "content": err_msg})

#     return chat_history, chat_history, None


# # ===================== WEBCAM HELPERS =====================

# camera = None
# is_running = False
# last_frame = None


# def initialize_camera():
#     global camera
#     if camera is None:
#         camera = cv2.VideoCapture(0)
#         if camera.isOpened():
#             camera.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
#             camera.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
#             camera.set(cv2.CAP_PROP_FPS, 30)
#             camera.set(cv2.CAP_PROP_BUFFERSIZE, 1)
#     return camera is not None and camera.isOpened()


# def start_webcam():
#     global is_running, last_frame
#     is_running = True
#     if not initialize_camera():
#         return None

#     ret, frame = camera.read()
#     if ret and frame is not None:
#         frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
#         last_frame = frame
#         return frame
#     return last_frame


# def stop_webcam():
#     global is_running, camera
#     is_running = False
#     if camera is not None:
#         camera.release()
#         camera = None
#     return None


# def get_webcam_frame():
#     global camera, is_running, last_frame

#     if not is_running or camera is None:
#         return last_frame

#     if camera.get(cv2.CAP_PROP_BUFFERSIZE) > 1:
#         for _ in range(int(camera.get(cv2.CAP_PROP_BUFFERSIZE)) - 1):
#             camera.read()

#     ret, frame = camera.read()
#     if ret and frame is not None:
#         frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
#         last_frame = frame
#         return frame
#     return last_frame


# # ===================== GRADIO UI =====================

# with gr.Blocks() as demo:
#     gr.Markdown(
#         "<h1 style='color: orange; text-align: center; font-size: 3em;'>"
#         " 👧🏼 AI Chatbot – Voice, Vision, Real Images, Maps & Image Q&A</h1>"
#     )

#     with gr.Tabs():
#         # -------- TAB 1: Chatbot --------
#         with gr.Tab("Chatbot"):
#             with gr.Row():
#                 # Left: webcam
#                 with gr.Column(scale=1):
#                     gr.Markdown("### Webcam Feed (for vision questions)")

#                     with gr.Row():
#                         start_btn = gr.Button("Start Camera", variant="primary")
#                         stop_btn = gr.Button("Stop Camera", variant="secondary")

#                     webcam_output = gr.Image(
#                         label="Live Feed",
#                         streaming=True,
#                         show_label=False,
#                         width=640,
#                         height=480,
#                     )

#                     webcam_timer = gr.Timer(0.033)

#                 # Right: chat + image
#                 with gr.Column(scale=1):
#                     gr.Markdown("### Chat Interface")

#                     chatbot = gr.Chatbot(
#                         label="Conversation",
#                         height=400,
#                         show_label=False,
#                     )

#                     chat_state = gr.State([])

#                     user_input = gr.Textbox(
#                         label="Type your message",
#                         placeholder=(
#                             "Examples:\n"
#                             "- 'Tell me about AMC Engineering College Bangalore'\n"
#                             "- 'Give images of AMC Engineering College Bangalore'\n"
#                             "- 'Show a beautiful tourist place with mountains and lake'\n"
#                             "- 'Where is AMC Engineering College Bangalore'\n"
#                             "- 'Show location of Mysore Palace on map'\n"
#                             "- 'Direction to Cubbon Park in Bangalore'"
#                         ),
#                         lines=3,
#                     )

#                     with gr.Row():
#                         send_btn = gr.Button("Send", variant="primary")
#                         voice_btn = gr.Button(
#                             "🎙️ Start Voice Turn", variant="secondary"
#                         )
#                         clear_btn = gr.Button("Clear Chat")

#                     chat_image_output = gr.Image(
#                         label="Image generated from chat (if any)",
#                         height=256,
#                     )

#                     gr.Markdown(
#                         "*When you ask for **images/photos** of a college/place, "
#                         "I'll fetch a **real photo** from Pexels.\n"
#                         "When you ask for **location / directions**, I'll give **Google Maps links**.*"
#                     )

#             start_btn.click(fn=start_webcam, outputs=webcam_output)
#             stop_btn.click(fn=stop_webcam, outputs=webcam_output)
#             webcam_timer.tick(
#                 fn=get_webcam_frame,
#                 outputs=webcam_output,
#                 show_progress=False,
#             )

#             user_input.submit(
#                 fn=text_turn,
#                 inputs=[user_input, chat_state],
#                 outputs=[chatbot, chat_state, user_input, chat_image_output],
#             )

#             send_btn.click(
#                 fn=text_turn,
#                 inputs=[user_input, chat_state],
#                 outputs=[chatbot, chat_state, user_input, chat_image_output],
#             )

#             voice_btn.click(
#                 fn=voice_turn,
#                 inputs=chat_state,
#                 outputs=[chatbot, chat_state, chat_image_output],
#             )

#             clear_btn.click(
#                 fn=lambda: ([], [], None),
#                 outputs=[chatbot, chat_state, chat_image_output],
#             )

#         # -------- TAB 2: Image Generator (manual) --------
#         with gr.Tab("Image Generator"):
#             gr.Markdown(
#                 "### Generate Real Images from Text (Pexels)\n"
#                 "Enter any place/college/tourist topic."
#             )

#             img_prompt = gr.Textbox(
#                 label="Image Description",
#                 placeholder=(
#                     "Examples:\n"
#                     "- AMC Engineering College Bangalore campus\n"
#                     "- Beautiful tourist place with mountains and lake\n"
#                     "- Night city skyline with lights"
#                 ),
#                 lines=3,
#             )

#             generate_img_btn = gr.Button("Generate Image", variant="primary")

#             img_output = gr.Image(
#                 label="Generated Image",
#                 height=512,
#             )

#             img_status = gr.Markdown()

#             generate_img_btn.click(
#                 fn=image_generator_ui,
#                 inputs=img_prompt,
#                 outputs=[img_output, img_status],
#             )

#         # -------- TAB 3: Image Q&A (Upload + Analyze) --------
#         with gr.Tab("Image Q&A"):
#             gr.Markdown(
#                 "### Upload an image and ask a question about it\n"
#                 "Examples:\n"
#                 "- 'How many people are in this photo?'\n"
#                 "- 'What is written on the board?'\n"
#                 "- 'Describe the scene in this image.'"
#             )

#             with gr.Row():
#                 uploaded_image = gr.Image(
#                     label="Upload Image",
#                     type="pil",
#                     height=400,
#                 )
#                 image_question = gr.Textbox(
#                     label="Your question about this image",
#                     placeholder=(
#                         "Example: How many people are in this photo?\n"
#                         "Example: What colour is my dress?\n"
#                         "Example: What is written on the paper?"
#                     ),
#                     lines=4,
#                 )

#             analyze_btn = gr.Button("Analyze Image", variant="primary")
#             image_answer = gr.Markdown()

#             analyze_btn.click(
#                 fn=analyze_uploaded_image,
#                 inputs=[uploaded_image, image_question],
#                 outputs=image_answer,
#             )


# if __name__ == "__main__":
#     demo.launch(
#         server_name="0.0.0.0",
#         server_port=7861,
#         share=False,
#         debug=True,
#     )

# main.py – AI Chatbot with Voice, Vision & Real Image Generator (Pexels API)
# + Google Maps location & directions (text + voice)
# + Image Upload & Q&A (Groq Vision)
# + Voice support for Image Generator & Image Q&A tabs

import env_loader  # loads .env
import os

from speech_to_text import record_audio, transcribe_with_groq
from ai_agent import ask_agent
from text_to_speech import text_to_speech_with_gtts  # gTTS only

import gradio as gr
import cv2

from PIL import Image
import requests
import io
import urllib.parse   # for Google Maps URLs
import re             # for simple place extraction

from groq import Groq   # for image analysis
import base64           # for encoding uploaded image

audio_filepath = "audio_question.mp3"

# ========= ENV KEYS =========
PEXELS_API_KEY = os.getenv("PEXELS_API_KEY")
PEXELS_URL = "https://api.pexels.com/v1/search"

GROQ_API_KEY = os.getenv("GROQ_API_KEY")  # for uploaded image analysis


# ============= HELPER: CLEAN PROMPT FOR IMAGE QUERY =============

def clean_prompt_for_image(prompt: str) -> str:
    """
    Remove helper words like 'give images of', 'show', etc.,
    so the API uses mainly the place/college description.
    """
    if not prompt:
        return "college campus"

    text = prompt.strip()
    lower = text.lower()

    prefixes = [
        "give images of",
        "give image of",
        "show images of",
        "show image of",
        "show me images of",
        "show me image of",
        "generate image of",
        "generate images of",
        "create image of",
        "create images of",
        "give photos of",
        "show photos of",
        "give picture of",
        "show picture of",
        "give images",
        "show images",
        "show me",
        "give me",
    ]

    for p in prefixes:
        if lower.startswith(p):
            text = text[len(p):].strip(" ,.-?")
            break

    if not text:
        text = prompt.strip()

    return text


# ===================== REAL IMAGE GENERATOR (PEXELS) =====================

def fetch_real_image_from_pexels(topic: str):
    """
    Use Pexels API to fetch a real photo related to the topic.
    Returns (PIL Image or None, status_text).
    """
    if not PEXELS_API_KEY:
        return None, "⚠️ PEXELS_API_KEY is not set in .env"

    query = clean_prompt_for_image(topic)
    headers = {"Authorization": PEXELS_API_KEY}
    params = {"query": query, "per_page": 1}

    try:
        print(f"DEBUG: Calling Pexels with query: {query}")
        resp = requests.get(PEXELS_URL, headers=headers, params=params)

        if resp.status_code != 200:
            print("Pexels API error:", resp.status_code, resp.text)
            return None, f"❌ Pexels API error: {resp.status_code}"

        data = resp.json()
        photos = data.get("photos", [])
        if not photos:
            return None, "❌ No images found for this topic."

        image_url = photos[0]["src"]["large"]
        img_resp = requests.get(image_url)
        img = Image.open(io.BytesIO(img_resp.content)).convert("RGB")

        status = (
            f"📷 Real photo fetched from Pexels for: _{query}_\n"
            "_Note: This may be a similar place/college, not exact._"
        )
        return img, status

    except Exception as e:
        print("Pexels request failed:", e)
        return None, f"❌ Failed to fetch image: {e}"


def generate_image_from_prompt(prompt: str):
    """
    Wrapper used by both Chatbot & Image Generator tab.
    Returns (PIL Image or None, status_text).
    """
    prompt = (prompt or "").strip()
    if not prompt:
        return None, "⚠️ Please enter a description."

    return fetch_real_image_from_pexels(prompt)


def image_generator_ui(prompt: str):
    return generate_image_from_prompt(prompt)


def message_wants_image(message: str) -> bool:
    """
    Decide if the user is asking for an image (especially about colleges/places).
    """
    if not message:
        return False

    text = message.lower()

    image_words = [
        "image", "images", "photo", "photos", "picture", "pictures", "pic", "pics"
    ]
    place_words = [
        "college", "campus", "school", "university", "tourist", "place",
        "temple", "beach", "mountain", "park", "city"
    ]

    if any(w in text for w in image_words):
        return True

    if any(pw in text for pw in place_words) and any(
        x in text for x in ["show", "give", "generate", "create", "see", "images of"]
    ):
        return True

    return False


# ===================== LOCATION / GOOGLE MAPS HELPERS =====================

def is_location_query(message: str) -> bool:
    """
    Detect if user is asking for location or directions.
    Works for both text & voice input.
    """
    if not message:
        return False

    text = message.lower()

    keywords = [
        "location of",
        "where is",
        "where exactly is",
        "map of",
        "show on map",
        "google map",
        "google maps",
        "direction to",
        "directions to",
        "how to reach",
        "how to go to",
        "how to go",
        "route to",
        "way to",
    ]

    return any(k in text for k in keywords)


def extract_place_name_for_map(text: str) -> str:
    """
    Extract place/college name from a natural language query.
    Example: 'where is amc engineering college bangalore'
             -> 'Amc Engineering College Bangalore'
    """
    text = text.strip()

    pattern = r"(?:location of|where is|where exactly is|directions to|direction to|how to reach|map of|way to|route to)\s+(.+)"
    match = re.search(pattern, text, flags=re.IGNORECASE)
    if match:
        return match.group(1).strip().title()

    return text.title()


def build_google_maps_response(place_query: str) -> str:
    """
    Build a response string with Google Maps search + directions links.
    """
    place = extract_place_name_for_map(place_query)
    encoded = urllib.parse.quote_plus(place)

    maps_link = f"https://www.google.com/maps/search/?api=1&query={encoded}"
    directions_link = f"https://www.google.com/maps/dir/?api=1&destination={encoded}"

    response = (
        f"📍 **Location: {place}**\n\n"
        f"🔗 View on Google Maps:\n{maps_link}\n\n"
        f"🧭 Get Directions (from your current location):\n{directions_link}\n\n"
        "➡ Open these links in your browser or Google Maps app."
    )
    return response


# ===================== IMAGE UPLOAD + Q&A (GROQ VISION) =====================

def analyze_uploaded_image(uploaded_image, question: str) -> str:
    """
    Analyze an uploaded image with a user question using Groq vision model.
    """
    if uploaded_image is None:
        return "⚠️ Please upload an image first."

    if not question or not question.strip():
        return "⚠️ Please type your question about the image."

    if not GROQ_API_KEY:
        return (
            "⚠️ GROQ_API_KEY not set in .env.\n"
            "Image Q&A needs your Groq API key."
        )

    try:
        # Convert PIL image to base64 JPEG
        buf = io.BytesIO()
        uploaded_image = uploaded_image.convert("RGB")
        uploaded_image.save(buf, format="JPEG")
        img_b64 = base64.b64encode(buf.getvalue()).decode("utf-8")

        client = Groq(api_key=GROQ_API_KEY)
        model = "meta-llama/llama-4-maverick-17b-128e-instruct"

        messages = [
            {
                "role": "user",
                "content": [
                    {"type": "text", "text": question},
                    {
                        "type": "image_url",
                        "image_url": {
                            "url": f"data:image/jpeg;base64,{img_b64}",
                        },
                    },
                ],
            }
        ]

        chat_completion = client.chat.completions.create(
            model=model,
            messages=messages,
        )

        answer = chat_completion.choices[0].message.content
        return f"🧠 **Image analysis result:**\n\n{answer}"

    except Exception as e:
        print("Error while analyzing uploaded image:", e)
        return f"❌ Error while analyzing image: {e}"


# ===================== TEXT TURN (TYPE MESSAGE) =====================

def text_turn(user_message, chat_history):
    if chat_history is None:
        chat_history = []

    if not user_message or not user_message.strip():
        return chat_history, chat_history, "", None

    chat_history.append({"role": "user", "content": user_message})

    img = None

    # 1️⃣ If user is asking for location / directions → reply with Google Maps links
    if is_location_query(user_message):
        bot_text = build_google_maps_response(user_message)
    else:
        # 2️⃣ Else, check if they want an image
        wants_img = message_wants_image(user_message)
        print("DEBUG: message_wants_image =", wants_img, "for:", user_message)

        if wants_img:
            img, status = generate_image_from_prompt(user_message)
            bot_text = status
        else:
            # 3️⃣ Normal chatbot reply
            try:
                bot_text = ask_agent(user_query=user_message)
            except Exception as e:
                bot_text = f"Oops, I ran into an error: {e}"

    chat_history.append({"role": "assistant", "content": bot_text})

    # Voice feedback (TTS) for all replies, including map directions
    try:
        text_to_speech_with_gtts(
            input_text=bot_text,
            output_filepath="final.mp3",
        )
    except Exception as e:
        chat_history.append(
            {"role": "system", "content": f"(Could not play audio: {e})"}
        )

    return chat_history, chat_history, "", img


# ===================== VOICE TURN (ONE INTERAfilpCTION) =====================

def voice_turn(chat_history):
    """
    Voice interaction (Chatbot tab):
    - Record from mic
    - Convert to text with Groq
    - If location query → Google Maps links
    - Else normal ask_agent()
    - Speak reply with gTTS
    """
    if chat_history is None:
        chat_history = []

    try:
        print("🎧 AI Chatbot is listening...")
        print("🎤 Start speaking...")
        record_audio(file_path=audio_filepath)

        user_input = transcribe_with_groq(audio_filepath)

        if not user_input:
            msg = "I didn't catch that, please try again."
            print("❗", msg)
            chat_history.append({"role": "system", "content": msg})
            return chat_history, chat_history, None

        print(f"\n🧑 You: {user_input}")
        chat_history.append({"role": "user", "content": user_input})

        # ✅ Location logic added for voice as well
        if is_location_query(user_input):
            bot_text = build_google_maps_response(user_input)
        else:
            bot_text = ask_agent(user_query=user_input)

        print(f"🤖 AI Chatbot: {bot_text}\n")

        text_to_speech_with_gtts(
            input_text=bot_text,
            output_filepath="final.mp3",
        )

        chat_history.append({"role": "assistant", "content": bot_text})

    except Exception as e:
        err_msg = f"Error during voice interaction: {e}"
        print("💥", err_msg)
        chat_history.append({"role": "system", "content": err_msg})

    return chat_history, chat_history, None


# ===================== VOICE: IMAGE GENERATOR TAB =====================

def image_generator_voice_turn(current_prompt: str):
    """
    Voice for Image Generator tab:
    - Record description by voice
    - Transcribe with Groq
    - Generate image from that description
    Returns: (recognized_text, image, status)
    """
    try:
        print("🎧 Image Generator listening for description...")
        record_audio(file_path=audio_filepath)
        spoken = transcribe_with_groq(audio_filepath)

        if not spoken:
            return current_prompt, None, "⚠️ I didn't catch that, please try again."

        print(f"🧑 Voice image prompt: {spoken}")
        img, status = generate_image_from_prompt(spoken)
        return spoken, img, status

    except Exception as e:
        err = f"❌ Voice image generation error: {e}"
        print(err)
        return current_prompt, None, err


# ===================== VOICE: IMAGE Q&A TAB =====================

def image_qa_voice_turn(uploaded_image, current_question: str):
    """
    Voice for Image Q&A tab:
    - Require uploaded image
    - Record question by voice
    - Transcribe with Groq
    - Run analyze_uploaded_image
    - Speak answer with gTTS
    Returns: (recognized_question, answer_markdown)
    """
    if uploaded_image is None:
        return current_question, "⚠️ Please upload an image first."

    try:
        print("🎧 Image Q&A listening for question...")
        record_audio(file_path=audio_filepath)
        spoken = transcribe_with_groq(audio_filepath)

        if not spoken:
            return current_question, "⚠️ I didn't catch your question, please try again."

        print(f"🧑 Voice image question: {spoken}")
        answer = analyze_uploaded_image(uploaded_image, spoken)

        # Optional: speak the answer
        try:
            text_to_speech_with_gtts(
                input_text=answer,
                output_filepath="final.mp3",
            )
        except Exception as e:
            print("TTS error in Image Q&A:", e)

        return spoken, answer

    except Exception as e:
        err = f"❌ Voice image Q&A error: {e}"
        print(err)
        return current_question, err


# ===================== WEBCAM HELPERS =====================

camera = None
is_running = False
last_frame = None


def initialize_camera():
    global camera
    if camera is None:
        camera = cv2.VideoCapture(0)
        if camera.isOpened():
            camera.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
            camera.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
            camera.set(cv2.CAP_PROP_FPS, 30)
            camera.set(cv2.CAP_PROP_BUFFERSIZE, 1)
    return camera is not None and camera.isOpened()


def start_webcam():
    global is_running, last_frame
    is_running = True
    if not initialize_camera():
        return None

    ret, frame = camera.read()
    if ret and frame is not None:
        frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        last_frame = frame
        return frame
    return last_frame


def stop_webcam():
    global is_running, camera
    is_running = False
    if camera is not None:
        camera.release()
        camera = None
    return None


def get_webcam_frame():
    global camera, is_running, last_frame

    if not is_running or camera is None:
        return last_frame

    if camera.get(cv2.CAP_PROP_BUFFERSIZE) > 1:
        for _ in range(int(camera.get(cv2.CAP_PROP_BUFFERSIZE)) - 1):
            camera.read()

    ret, frame = camera.read()
    if ret and frame is not None:
        frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        last_frame = frame
        return frame
    return last_frame


# ===================== GRADIO UI =====================

with gr.Blocks() as demo:
    gr.Markdown(
        "<h1 style='color: orange; text-align: center; font-size: 3em;'>"
        " 👧🏼 AI Chatbot – Voice, Vision, Real Images, Maps & Image Q&A</h1>"
    )

    with gr.Tabs():
        # -------- TAB 1: Chatbot --------
        with gr.Tab("Chatbot"):
            with gr.Row():
                # Left: webcam
                with gr.Column(scale=1):
                    gr.Markdown("### Webcam Feed (for vision questions)")

                    with gr.Row():
                        start_btn = gr.Button("Start Camera", variant="primary")
                        stop_btn = gr.Button("Stop Camera", variant="secondary")

                    webcam_output = gr.Image(
                        label="Live Feed",
                        streaming=True,
                        show_label=False,
                        width=640,
                        height=480,
                    )

                    webcam_timer = gr.Timer(0.033)

                # Right: chat + image
                with gr.Column(scale=1):
                    gr.Markdown("### Chat Interface")

                    chatbot = gr.Chatbot(
                        label="Conversation",
                        height=400,
                        show_label=False,
                    )

                    chat_state = gr.State([])

                    user_input = gr.Textbox(
                        label="Type your message",
                        placeholder=(
                            "Examples:\n"
                            "- 'Tell me about AMC Engineering College Bangalore'\n"
                            "- 'Give images of AMC Engineering College Bangalore'\n"
                            "- 'Show a beautiful tourist place with mountains and lake'\n"
                            "- 'Where is AMC Engineering College Bangalore'\n"
                            "- 'Show location of Mysore Palace on map'\n"
                            "- 'Direction to Cubbon Park in Bangalore'"
                        ),
                        lines=3,
                    )

                    with gr.Row():
                        send_btn = gr.Button("Send", variant="primary")
                        voice_btn = gr.Button(
                            "🎙️ Start Voice Turn", variant="secondary"
                        )
                        clear_btn = gr.Button("Clear Chat")

                    chat_image_output = gr.Image(
                        label="Image generated from chat (if any)",
                        height=256,
                    )

                    gr.Markdown(
                        "*When you ask for **images/photos** of a college/place, "
                        "I'll fetch a **real photo** from Pexels.\n"
                        "When you ask for **location / directions**, I'll give **Google Maps links**.*"
                    )

            start_btn.click(fn=start_webcam, outputs=webcam_output)
            stop_btn.click(fn=stop_webcam, outputs=webcam_output)
            webcam_timer.tick(
                fn=get_webcam_frame,
                outputs=webcam_output,
                show_progress=False,
            )

            user_input.submit(
                fn=text_turn,
                inputs=[user_input, chat_state],
                outputs=[chatbot, chat_state, user_input, chat_image_output],
            )

            send_btn.click(
                fn=text_turn,
                inputs=[user_input, chat_state],
                outputs=[chatbot, chat_state, user_input, chat_image_output],
            )

            voice_btn.click(
                fn=voice_turn,
                inputs=chat_state,
                outputs=[chatbot, chat_state, chat_image_output],
            )

            clear_btn.click(
                fn=lambda: ([], [], None),
                outputs=[chatbot, chat_state, chat_image_output],
            )

        # -------- TAB 2: Image Generator (manual) --------
        with gr.Tab("Image Generator"):
            gr.Markdown(
                "### Generate Real Images from Text (Pexels)\n"
                "Type a description OR use your voice."
            )

            img_prompt = gr.Textbox(
                label="Image Description",
                placeholder=(
                    "Examples:\n"
                    "- AMC Engineering College Bangalore campus\n"
                    "- Beautiful tourist place with mountains and lake\n"
                    "- Night city skyline with lights"
                ),
                lines=3,
            )

            with gr.Row():
                generate_img_btn = gr.Button("Generate Image", variant="primary")
                voice_img_btn = gr.Button("🎙 Voice Description", variant="secondary")

            img_output = gr.Image(
                label="Generated Image",
                height=512,
            )

            img_status = gr.Markdown()

            generate_img_btn.click(
                fn=image_generator_ui,
                inputs=img_prompt,
                outputs=[img_output, img_status],
            )

            # Voice-based image generation
            voice_img_btn.click(
                fn=image_generator_voice_turn,
                inputs=img_prompt,
                outputs=[img_prompt, img_output, img_status],
            )

        # -------- TAB 3: Image Q&A (Upload + Analyze) --------
        with gr.Tab("Image Q&A"):
            gr.Markdown(
                "### Upload an image and ask a question about it\n"
                "You can type or speak your question."
            )

            with gr.Row():
                uploaded_image = gr.Image(
                    label="Upload Image",
                    type="pil",
                    height=400,
                )
                image_question = gr.Textbox(
                    label="Your question about this image",
                    placeholder=(
                        "Example: How many people are in this photo?\n"
                        "Example: What colour is my dress?\n"
                        "Example: What is written on the paper?"
                    ),
                    lines=4,
                )

            with gr.Row():
                analyze_btn = gr.Button("Analyze Image", variant="primary")
                voice_qa_btn = gr.Button("🎙 Voice Question", variant="secondary")

            image_answer = gr.Markdown()

            analyze_btn.click(
                fn=analyze_uploaded_image,
                inputs=[uploaded_image, image_question],
                outputs=image_answer,
            )

            # Voice-based image Q&A
            voice_qa_btn.click(
                fn=image_qa_voice_turn,
                inputs=[uploaded_image, image_question],
                outputs=[image_question, image_answer],
            )


if __name__ == "__main__":
    demo.launch(
        server_name="0.0.0.0",
        server_port=7862,
        share=False,
        debug=True,
    )
    
