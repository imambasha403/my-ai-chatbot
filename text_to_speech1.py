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

# import os
# import elevenlabs
# from elevenlabs.client import ElevenLabs
# import subprocess
# import platform
# from gtts import gTTS


# ELEVENLABS_API_KEY = os.environ.get("ELEVENLABS_API_KEY")

# if not ELEVENLABS_API_KEY:
#     raise ValueError(
#         "ELEVENLABS_API_KEY is not set. Please set it as an environment "
#         "variable or hard-code it temporarily for testing."
#     )


# def play_audio(output_filepath: str):
#     os_name = platform.system()
#     try:
#         if os_name == "Darwin":  # macOS
#             subprocess.run(['afplay', output_filepath])
#         elif os_name == "Windows":  # Windows
#             subprocess.run([
#                 'powershell',
#                 '-c',
#                 f'(New-Object Media.SoundPlayer "{output_filepath}").PlaySync();'
#             ])
#         elif os_name == "Linux":  # Linux
#             subprocess.run(['aplay', output_filepath])  # or mpg123/ffplay
#         else:
#             raise OSError("Unsupported operating system")
#     except Exception as e:
#         print(f"An error occurred while trying to play the audio: {e}")


# def text_to_speech_with_elevenlabs(input_text, output_filepath):
#     client = ElevenLabs(api_key=ELEVENLABS_API_KEY)

#     try:
#         audio = client.text_to_speech.convert(
#             text=input_text,
#             voice_id="ZF6FPAbjXT4488VcRRnw",
#             model_id="eleven_multilingual_v2",
#             output_format="mp3_22050_32",
#         )
#         elevenlabs.save(audio, output_filepath)
#         play_audio(output_filepath)
#     except Exception as e:
#         print("Error using ElevenLabs TTS:", e)


# def text_to_speech_with_gtts(input_text, output_filepath):
#     language = "en"

#     try:
#         audioobj = gTTS(
#             text=input_text,
#             lang=language,
#             slow=False
#         )
#         audioobj.save(output_filepath)
#         play_audio(output_filepath)
#     except Exception as e:
#         print("Error using gTTS:", e)


# if __name__ == "__main__":
#     input_text = "Hi, I am doing fine, how are you? This is a test for AI with Hassan"
#     output_filepath = "test_text_to_speech.mp3"

#     text_to_speech_with_elevenlabs(input_text, output_filepath)
#     # text_to_speech_with_gtts(input_text, output_filepath)

# import os
# import elevenlabs
# from elevenlabs.client import ElevenLabs
# import subprocess
# import platform
# from gtts import gTTS


# ELEVENLABS_API_KEY = os.environ.get("ELEVENLABS_API_KEY")


# def play_audio(output_filepath):
#     os_name = platform.system()

#     try:
#         if os_name == "Darwin":  # macOS
#             subprocess.run(["afplay", output_filepath])

#         elif os_name == "Windows":  # Windows
#             # Use the default app to open/play the file
#             os.startfile(output_filepath)     # ✅ works for mp3, wav, etc.

#             # If you *really* want PowerShell, you can also do:
#             # subprocess.run(["powershell", "-c", f'Start-Process "{output_filepath}"'])

#         elif os_name == "Linux":  # Linux
#             subprocess.run(["aplay", output_filepath])  # or 'mpg123' / 'ffplay'
#         else:
#             raise OSError("Unsupported operating system")
#     except Exception as e:
#         print(f"An error occurred while trying to play the audio: {e}")


# def text_to_speech_with_elevenlabs(input_text, output_filepath):
#     client = ElevenLabs(api_key=ELEVENLABS_API_KEY)

#     audio = client.text_to_speech.convert(
#         text=input_text,
#         voice_id="ZF6FPAbjXT4488VcRRnw",  # your voice id
#         model_id="eleven_multilingual_v2",
#         output_format="mp3_22050_32",      # mp3 is fine now
#     )
#     elevenlabs.save(audio, output_filepath)
#     play_audio(output_filepath)


# def text_to_speech_with_gtts(input_text, output_filepath):
#     language = "en"

#     audioobj = gTTS(
#         text=input_text,
#         lang=language,
#         slow=False
#     )
#     audioobj.save(output_filepath)
#     play_audio(output_filepath)


# if __name__ == "__main__":
#     input_text = "Hi, I am doing fine, how are you? This is ai chatbot with voice and vision"
#     output_filepath = "test_text_to_speech.mp3"

#     text_to_speech_with_elevenlabs(input_text, output_filepath)
#     # text_to_speech_with_gtts(input_text, output_filepath)



# import os
# import subprocess
# import platform

# import elevenlabs
# from elevenlabs.client import ElevenLabs
# from elevenlabs import save  # ✅ use this instead of elevenlabs.save
# from gtts import gTTS

# # OPTIONAL: if you want to load .env directly from Python
# # (only needed if uv is NOT loading .env for you)
# try:
#     from dotenv import load_dotenv
#     load_dotenv()  # will read .env in the project root
# except ImportError:
#     # If python-dotenv isn't installed, this will just be skipped
#     pass

# # 🔑 Read API key from environment
# ELEVENLABS_API_KEY = os.environ.get("ELEVENLABS_API_KEY")

# # Debug prints (you can comment these out later)
# print("ELEVENLABS_API_KEY prefix:", ELEVENLABS_API_KEY[:5] if ELEVENLABS_API_KEY else None)
# print("ELEVENLABS_API_KEY length:", len(ELEVENLABS_API_KEY) if ELEVENLABS_API_KEY else 0)


# def play_audio(output_filepath: str) -> None:
#     os_name = platform.system()

#     try:
#         if os_name == "Darwin":  # macOS
#             subprocess.run(["afplay", output_filepath], check=False)

#         elif os_name == "Windows":  # Windows
#             # Use the default app to open/play the file
#             os.startfile(output_filepath)  # type: ignore[attr-defined]

#         elif os_name == "Linux":  # Linux
#             subprocess.run(["aplay", output_filepath], check=False)  # or 'mpg123' / 'ffplay'
#         else:
#             raise OSError(f"Unsupported operating system: {os_name}")
#     except Exception as e:
#         print(f"An error occurred while trying to play the audio: {e}")


# def text_to_speech_with_elevenlabs(input_text: str, output_filepath: str) -> None:
#     if not ELEVENLABS_API_KEY:
#         raise ValueError(
#             "ELEVENLABS_API_KEY is not set. "
#             "Make sure it's in your .env or environment variables."
#         )

#     client = ElevenLabs(api_key=ELEVENLABS_API_KEY)

#     try:
#         audio = client.text_to_speech.convert(
#             text=input_text,
#             voice_id="ZF6FPAbjXT4488VcRRnw",  # your voice id
#             model_id="eleven_multilingual_v2",
#             output_format="mp3_22050_32",      # mp3 is fine
#         )
#         save(audio, output_filepath)
#         play_audio(output_filepath)

#     except elevenlabs.core.api_error.ApiError as e:
#         print("❌ ElevenLabs API error:", e)
#         print(
#             "If it says 'invalid_api_key', either:\n"
#             "  1) ELEVENLABS_API_KEY is wrong/old, or\n"
#             "  2) it's not loaded correctly from .env."
#         )
#         raise


# def text_to_speech_with_gtts(input_text: str, output_filepath: str) -> None:
#     language = "en"

#     audioobj = gTTS(
#         text=input_text,
#         lang=language,
#         slow=False
#     )
#     audioobj.save(output_filepath)
#     play_audio(output_filepath)


# if __name__ == "__main__":
#     input_text = "Hi, I am doing fine, how are you? This is AI chatbot with voice and vision."
#     output_filepath = "test_text_to_speech.mp3"

#     text_to_speech_with_elevenlabs(input_text, output_filepath)
#     # text_to_speech_with_gtts(input_text, output_filepath)

# import os
# import subprocess
# import platform

# import elevenlabs
# from elevenlabs.client import ElevenLabs
# from elevenlabs import save  # ✅ use this instead of elevenlabs.save
# from gtts import gTTS

# # OPTIONAL: if you want to load .env directly from Python
# # (only needed if uv is NOT loading .env for you)
# try:
#     from dotenv import load_dotenv
#     load_dotenv()  # will read .env in the project root
# except ImportError:
#     # If python-dotenv isn't installed, this will just be skipped
#     pass

# # 🔑 Read API key from environment
# ELEVENLABS_API_KEY = os.environ.get("ELEVENLABS_API_KEY")

# # Debug prints (you can comment these out later)
# print("ELEVENLABS_API_KEY prefix:", ELEVENLABS_API_KEY[:5] if ELEVENLABS_API_KEY else None)
# print("ELEVENLABS_API_KEY length:", len(ELEVENLABS_API_KEY) if ELEVENLABS_API_KEY else 0)


# def play_audio(output_filepath: str) -> None:
#     os_name = platform.system()

#     try:
#         if os_name == "Darwin":  # macOS
#             subprocess.run(["afplay", output_filepath], check=False)

#         elif os_name == "Windows":  # Windows
#             # Use the default app to open/play the file
#             os.startfile(output_filepath)  # type: ignore[attr-defined]

#         elif os_name == "Linux":  # Linux
#             subprocess.run(["aplay", output_filepath], check=False)  # or 'mpg123' / 'ffplay'
#         else:
#             raise OSError(f"Unsupported operating system: {os_name}")
#     except Exception as e:
#         print(f"An error occurred while trying to play the audio: {e}")


# def text_to_speech_with_elevenlabs(input_text: str, output_filepath: str) -> None:
#     if not ELEVENLABS_API_KEY:
#         raise ValueError(
#             "ELEVENLABS_API_KEY is not set. "
#             "Make sure it's in your .env or environment variables."
#         )

#     client = ElevenLabs(api_key=ELEVENLABS_API_KEY)

#     try:
#         audio = client.text_to_speech.convert(
#             text=input_text,
#             voice_id="ZF6FPAbjXT4488VcRRnw",  # your voice id
#             model_id="eleven_multilingual_v2",
#             output_format="mp3_22050_32",      # mp3 is fine
#         )
#         save(audio, output_filepath)
#         play_audio(output_filepath)

#     except elevenlabs.core.api_error.ApiError as e:
#         print("❌ ElevenLabs API error:", e)
#         print(
#             "If it says 'invalid_api_key', either:\n"
#             "  1) ELEVENLABS_API_KEY is wrong/old, or\n"
#             "  2) it's not loaded correctly from .env."
#         )
#         raise


# def text_to_speech_with_gtts(input_text: str, output_filepath: str) -> None:
#     language = "en"

#     audioobj = gTTS(
#         text=input_text,
#         lang=language,
#         slow=False
#     )
#     audioobj.save(output_filepath)
#     play_audio(output_filepath)


# if __name__ == "__main__":
#     input_text = "Hi, I am doing fine, how are you? This is AI chatbot with voice and vision."
#     output_filepath = "test_text_to_speech.mp3"

#     text_to_speech_with_elevenlabs(input_text, output_filepath)
#     # text_to_speech_with_gtts(input_text, output_filepath)

