import os 
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("VOICE_API_KEY")


DEFAULT_VOICE_ID = "21m00Tcm4TlvDq8ikWAM"

BASE_URL = f"https://api.elevenlabs.io/v1/text-to-speech"

def Generate_tts(text: str, voice_id: str = DEFAULT_VOICE_ID):
    if not API_KEY:
        raise RuntimeError("ELEVENLABS_API_KEY not found")
    url = f"{BASE_URL}/{voice_id}"

    headers = {
        "xi-api-key": API_KEY,
        "Content-Type": "application/json",
        "Accept": "audio/mpeg"
    }
    
    payload = {
        "text": text,
        "model_id": "eleven_multilingual_v2",
    }


    response = requests.post(
        url, 
        headers=headers, 
        json=payload
    )

    print("Status Code:", response.status_code)

    if response.status_code != 200:
        print("Error:", response.text)
        raise RuntimeError("Text-to-speech request failed.")

    return response.content

