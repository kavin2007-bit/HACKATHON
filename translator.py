import requests
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_GEMINI_API_KEY")

if not GEMINI_API_KEY:
    raise ValueError("GEMINI_API_KEY not found in .env file")


def translate_text(text, source_lang, target_lang):
    """Translate text using Google Gemini API."""
    prompt = f"""
Translate from {source_lang} to {target_lang}.

Rules:
- Output only the translated text.
- Do not explain.
- Do not correct grammar.
- Do not repeat original text.

Text:
{text}
"""

    response = requests.post(
        "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent",
        headers={"Content-Type": "application/json"},
        json={
            "contents": [
                {
                    "parts": [
                        {"text": prompt}
                    ]
                }
            ],
            "generationConfig": {
                "temperature": 0.0,
                "maxOutputTokens": 500
            }
        },
        params={"key": GEMINI_API_KEY}
    )

    if response.status_code != 200:
        raise Exception(f"Translation failed: {response.text}")

    try:
        result = response.json()
        translated_text = result["candidates"][0]["content"]["parts"][0]["text"].strip()
        return translated_text
    except (KeyError, IndexError) as e:
        raise Exception(f"Failed to parse translation response: {e}")
