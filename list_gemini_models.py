#!/usr/bin/env python3
"""
List available Gemini models.
"""

import os
import sys
from pathlib import Path
from dotenv import load_dotenv
from google import genai

# Load .env
PROJECT_ROOT = Path(__file__).resolve().parent
load_dotenv(PROJECT_ROOT / ".env")

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_GEMINI_API_KEY")

if not GEMINI_API_KEY:
    print("ERROR: GEMINI_API_KEY not set")
    print("Please set GEMINI_API_KEY in .env file or environment")
    sys.exit(1)

print(f"Using API Key: ***{GEMINI_API_KEY[-8:]}")

client = genai.Client(api_key=GEMINI_API_KEY)

print("\nAvailable Gemini models:")
print("=" * 70)

try:
    # List cached models
    for model in client.models.list():
        print(f"  {model.name}")
        print(f"    Display Name: {model.display_name}")
        if hasattr(model, 'supported_generation_methods'):
            print(f"    Methods: {model.supported_generation_methods}")
        print()
except Exception as e:
    print(f"Error listing models: {e}")
    import traceback
    traceback.print_exc()
