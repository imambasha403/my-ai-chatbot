import env_loader 
import logging
import speech_recognition as sr
from pydub import AudioSegment
from io import BytesIO

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def record_audio(file_path, timeout=20, phrase_time_limit=None):
    """
    Function to record audio from the microphone and save it as an MP3 file.

    Args:
    file_path (str): Path to save the recorded audio file.
    timeout (int): Maximum time to wait for a phrase to start (in seconds).
    phrase_time_lfimit (int): Maximum time for the phrase to be recorded (in seconds).
    """
    recognizer = sr.Recognizer()
    
    try:
        with sr.Microphone() as source:
            logging.info("Adjusting for ambient noise...")
            recognizer.adjust_for_ambient_noise(source, duration=1)
            logging.info("Start speaking now...")
            
            # Record the audio
            audio_data = recognizer.listen(source, timeout=timeout, phrase_time_limit=phrase_time_limit)
            logging.info("Recording complete.")
            
            # Convert the recorded audio to an MP3 file
            wav_data = audio_data.get_wav_data()
            audio_segment = AudioSegment.from_wav(BytesIO(wav_data))
            audio_segment.export(file_path, format="mp3", bitrate="128k")
            
            logging.info(f"Audio saved to {file_path}")

    except Exception as e:
        logging.error(f"An error occurred: {e}")

import os
from pathlib import Path
from groq import Groq
# from dotenv import load_dotenv

# # ✅ 1. Resolve project ROOT directory
# BASE_DIR = Path(__file__).resolve().parent

# # ✅ 2. Force-load .env explicitly from project root
# ENV_PATH = BASE_DIR / ".env"
# load_dotenv(dotenv_path=ENV_PATH)

# ✅ 3. Validate API key clearly
# GROQ_API_KEY = os.getenv("GROQ_API_KEY")
# if not GROQ_API_KEY:
#     raise RuntimeError(
#         f"GROQ_API_KEY not found. Expected it in: {ENV_PATH}"
    # )
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
if not GROQ_API_KEY:
    raise RuntimeError("GROQ_API_KEY not found in environment")

def transcribe_with_groq(audio_filepath: str) -> str:
    client = Groq(api_key=GROQ_API_KEY)

    with open(audio_filepath, "rb") as audio_file:
        transcription = client.audio.transcriptions.create(
            file=audio_file,
            model="whisper-large-v3",
            language="en"
        )

    return transcription.text

# ✅ 4. Run test
if __name__ == "__main__":
    audio_filepath = "test_speech_to_text.mp3"
    print(transcribe_with_groq(audio_filepath))



# import os
# from groq import Groq


# def transcribe_with_groq(audio_filepath):
#     GROQ_API_KEY=os.environ.get("GROQ_API_KEY")
#     client=Groq(api_key=GROQ_API_KEY)
#     stt_model="whisper-large-v3"
#     audio_file=open(audio_filepath, "rb")
#     transcription=client.audio.transcriptions.create(
#         model=stt_model,
#         file=audio_file,
#         language="en"
#     )

#     return transcription.text

# audio_filepath = "test_speech_to_text.mp3"
# # record_audio(file_path)
# print(transcribe_with_groq(audio_filepath))

# import os
# from groq import Groq
# from dotenv import load_dotenv

# load_dotenv()

# def transcribe_with_groq(audio_filepath):
#     client = Groq(api_key=os.getenv("GROQ_API_KEY"))

#     with open(audio_filepath, "rb") as audio_file:
#         transcription = client.audio.transcriptions.create(
#             file=audio_file,
#             model="whisper-large-v3",
#             language="en"
#         )

#     return transcription.text

# audio_filepath="test_speech_to_text.mp3"
# print(transcribe_with_groq(audio_filepath))
