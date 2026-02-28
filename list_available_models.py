#!/usr/bin/env python3
"""List available Gemini models for the API key."""

import requests
import os
from dotenv import load_dotenv

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_GEMINI_API_KEY")

if not GEMINI_API_KEY:
    print("❌ GEMINI_API_KEY not found!")
    exit(1)

print("\n" + "="*70)
print("LISTING AVAILABLE GEMINI MODELS")
print("="*70)

response = requests.get(
    f"https://generativelanguage.googleapis.com/v1beta/models",
    params={"key": GEMINI_API_KEY},
    headers={"Content-Type": "application/json"}
)

if response.status_code == 200:
    data = response.json()
    models = data.get("models", [])
    print(f"\n✅ Found {len(models)} models:\n")
    for model in models:
        name = model.get("name", "").replace("models/", "")
        display_name = model.get("displayName", "")
        print(f"  • {name}")
        if display_name:
            print(f"    ({display_name})")
else:
    print(f"❌ Error: {response.status_code}")
    print(response.text)
