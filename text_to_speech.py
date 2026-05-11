# import os
# import elevenlabs
# from elevenlabs.client import ElevenLabs
# import subprocess
# import platform

# ELEVENLABS_API_KEY=os.environ.get("ELEVENLABS_API_KEY")


# def text_to_speech_with_elevenlabs(input_text, output_filepath):
#     client=ElevenLabs(api_key=ELEVENLABS_API_KEY)
#     audio=client.text_to_speech.convert(
#         text= input_text,
#         voice_id="ZF6FPAbjXT4488VcRRnw", #"JBFqnCBsd6RMkjVDRZzb",
#         model_id="eleven_multilingual_v2",
#         output_format= "mp3_22050_32",
#     )
#     elevenlabs.save(audio, output_filepath)
#     os_name = platform.system()
#     try:
#         if os_name == "Darwin":  # macOS
#             subprocess.run(['afplay', output_filepath])
#         elif os_name == "Windows":  # Windows
#             subprocess.run(['powershell', '-c', f'(New-Object Media.SoundPlayer "{output_filepath}").PlaySync();'])
#         elif os_name == "Linux":  # Linux
#             subprocess.run(['aplay', output_filepath])  # Alternative: use 'mpg123' or 'ffplay'
#         else:
#             raise OSError("Unsupported operating system")
#     except Exception as e:
#         print(f"An error occurred while trying to play the audio: {e}")


# from gtts import gTTS

# def text_to_speech_with_gtts(input_text, output_filepath):
#     language="en"

#     audioobj= gTTS(
#         text=input_text,
#         lang=language,
#         slow=False
#     )
#     audioobj.save(output_filepath)
#     os_name = platform.system()
#     try:
#         if os_name == "Darwin":  # macOS
#             subprocess.run(['afplay', output_filepath])
#         elif os_name == "Windows":  # Windows
#             subprocess.run(['powershell', '-c', f'(New-Object Media.SoundPlayer "{output_filepath}").PlaySync();'])
#         elif os_name == "Linux":  # Linux
#             subprocess.run(['aplay', output_filepath])  # Alternative: use 'mpg123' or 'ffplay'
#         else:
#             raise OSError("Unsupported operating system")
#     except Exception as e:
#         print(f"An error occurred while trying to play the audio: {e}")


# input_text = "Hi, I am doing fine, how are you? This is a test for AI with Hassan"
# output_filepath = "test_text_to_speech.mp3"
# text_to_speech_with_elevenlabs(input_text, output_filepath)
# #text_to_speech_with_gtts(input_text, output_filepath)

# import env_loader
# import os
# import elevenlabs
# from elevenlabs.client import ElevenLabs
# import subprocess
# import platform
# from gtts import gTTS

# ELEVENLABS_API_KEY = os.environ.get("ELEVENLABS_API_KEY")


# def play_audio(output_filepath: str):
#     os_name = platform.system()
#     try:
#         if os_name == "Darwin":  # macOS
#             subprocess.run(["afplay", output_filepath], check=True)
#         elif os_name == "Windows":  # Windows
#             # Open with the default associated player (Groove, VLC, etc.)
#             os.startfile(os.path.abspath(output_filepath))
#         elif os_name == "Linux":  # Linux
#             # Use any installed CLI player
#             subprocess.run(["aplay", output_filepath], check=True)  # or "ffplay", "mpg123", etc.
#         else:
#             raise OSError("Unsupported operating system")
#     except Exception as e:
#         print(f"An error occurred while trying to play the audio: {e}")


# def text_to_speech_with_elevenlabs(input_text, output_filepath):
#     client = ElevenLabs(api_key=ELEVENLABS_API_KEY)
#     audio = client.text_to_speech.convert(
#         text=input_text,
#         voice_id="ZF6FPAbjXT4488VcRRnw",
#         model_id="eleven_multilingual_v2",
#         output_format="mp3_22050_32",  # still mp3, this is fine
#     )
#     elevenlabs.save(audio, output_filepath)
#     play_audio(output_filepath)


# def text_to_speech_with_gtts(input_text, output_filepath):
#     language = "en"
#     audioobj = gTTS(text=input_text, lang=language, slow=False)
#     audioobj.save(output_filepath)
#     play_audio(output_filepath)


# if __name__ == "__main__":
#     input_text = "Hi, I am doing fine, how are you? This is a chatbot with voice and vision"
#     output_filepath = "test_text_to_speech.mp3"
#     text_to_speech_with_elevenlabs(input_text, output_filepath)
#     # text_to_speech_with_gtts(input_text, output_filepath)

# import os #final
# import subprocess
# import platform

# import env_loader  # 👈 ensures .env is loaded
# import elevenlabs
# from elevenlabs.client import ElevenLabs
# from gtts import gTTS

# ELEVENLABS_API_KEY = os.getenv("ELEVENLABS_API_KEY")

# if not ELEVENLABS_API_KEY:
#     raise RuntimeError("ELEVENLABS_API_KEY not found in environment")


# def play_audio(output_filepath: str):
#     os_name = platform.system()
#     try:
#         if os_name == "Darwin":  # macOS
#             subprocess.run(["afplay", output_filepath], check=True)
#         elif os_name == "Windows":  # Windows
#             # Use default player for mp3 (Groove, VLC, etc.)
#             os.startfile(os.path.abspath(output_filepath))
#         elif os_name == "Linux":  # Linux
#             subprocess.run(["aplay", output_filepath], check=True)
#         else:
#             raise OSError("Unsupported operating system")
#     except Exception as e:
#         print(f"An error occurred while trying to play the audio: {e}")


# def text_to_speech_with_elevenlabs(input_text, output_filepath):
#     client = ElevenLabs(api_key=ELEVENLABS_API_KEY)
#     audio = client.text_to_speech.convert(
#         text=input_text,
#         voice_id="ZF6FPAbjXT4488VcRRnw",
#         model_id="eleven_multilingual_v2",
#         output_format="mp3_22050_32",
#     )
#     elevenlabs.save(audio, output_filepath)
#     play_audio(output_filepath)


# def text_to_speech_with_gtts(input_text, output_filepath):
#     language = "en"
#     audioobj = gTTS(text=input_text, lang=language, slow=False)
#     audioobj.save(output_filepath)
#     play_audio(output_filepath)


# if __name__ == "__main__":
#     # input_text = "Hi, I am doing fine, how are you? This is a chatbot with voice and vision"
#     # output_filepath = "test_text_to_speech.mp3"
#     # text_to_speech_with_elevenlabs(input_text, output_filepath)
#     # # text_to_speech_with_gtts(input_text, output_filepath)
#     pass#final

# text_to_speech.py

import os
import subprocess
import platform

import env_loader  # ensure .env is loaded (even though gTTS doesn't need it)
from gtts import gTTS


def play_audio(output_filepath: str):
    """Play an mp3 file using the default player on the OS."""
    os_name = platform.system()
    try:
        if os_name == "Darwin":  # macOS
            subprocess.run(["afplay", output_filepath], check=True)
        elif os_name == "Windows":  # Windows
            # Open with the default associated player (Groove, VLC, etc.)
            os.startfile(os.path.abspath(output_filepath))
        elif os_name == "Linux":  # Linux
            subprocess.run(["aplay", output_filepath], check=True)  # or mpg123/ffplay
        else:
            raise OSError("Unsupported operating system")
    except Exception as e:
        print(f"An error occurred while trying to play the audio: {e}")


def text_to_speech_with_gtts(input_text: str, output_filepath: str):
    """
    Convert text to speech using gTTS (Google Text-to-Speech).
    This is now the ONLY TTS backend used in the project.
    """
    language = "en"
    audioobj = gTTS(text=input_text, lang=language, slow=False)
    audioobj.save(output_filepath)
    play_audio(output_filepath)


def text_to_speech_with_elevenlabs(input_text: str, output_filepath: str):
    """
    Deprecated wrapper kept for compatibility.

    Any code that still calls text_to_speech_with_elevenlabs will now
    simply use gTTS under the hood, so ElevenLabs API keys/credits
    are no longer needed.
    """
    print("[INFO] ElevenLabs TTS disabled. Using gTTS instead.")
    text_to_speech_with_gtts(input_text, output_filepath)


if __name__ == "__main__":
    # Simple test
    sample_text = "Hi, this is Dora speaking using gTTS only!"
    out_file = "test_text_to_speech_gtts.mp3"
    text_to_speech_with_gtts(sample_text, out_file)
