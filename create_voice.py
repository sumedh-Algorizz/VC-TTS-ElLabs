import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("VOICE_API_KEY")
URL = "https://api.elevenlabs.io/v1/voices/add"

def clone_voice(voice_name: str, audio_path:str) -> str:
    if not API_KEY:
        raise RuntimeError("VOICE_API_KEY not found in environment variables.")
    headers  = {
        "xi-api-key": API_KEY
    }

    files = {
        "files": (
            "my_voice.wav",
            open(audio_path, "rb"),
            "audio/wav"
        )
    }

    data = {
        "name": voice_name,
        "description": "A voice cloned from my own recordings."
    }

    response = requests.post(
        URL, 
        headers=headers, 
        files=files, 
    data=data
    )

    print("Status Code:", response.status_code)
    print(response.text)