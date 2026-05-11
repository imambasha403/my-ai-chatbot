# ffmpeg_bootstrap.py
import os
import warnings
import imageio_ffmpeg

# Get bundled ffmpeg (uv-safe)
ffmpeg_path = imageio_ffmpeg.get_ffmpeg_exe()

# Make ffmpeg visible to all libraries
os.environ["FFMPEG_BINARY"] = ffmpeg_path
os.environ["IMAGEIO_FFMPEG_EXE"] = ffmpeg_path

# Silence ONLY the known pydub ffmpeg warning (safe)
warnings.filterwarnings(
    "ignore",
    message="Couldn't find ffmpeg or avconv",
    category=RuntimeWarning,
)
