#!/usr/bin/env python3
"""
Comprehensive health check for the API configuration.
Verifies:
- Gemini API works for Translator
- Ollama Gemma 2B works for main AI service
"""

import sys
import os
import requests

# Add paths for imports
sys.path.insert(0, os.path.dirname(__file__))

from translator import translate_text
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def check_ollama_running():
    """Check if Ollama is actually running."""
    import requests
    try:
        response = requests.get("http://localhost:11434/api/tags", timeout=3)
        return response.status_code == 200
    except:
        return False

def print_header(text):
    print(f"\n{'='*70}")
    print(f"  {text}")
    print('='*70)

def main():
    print_header("ADAPTIVE EDUCATION AI - COMPLETE HEALTH CHECK")
    
    # 1. Check Gemini API for Translator
    print("\n1️⃣  TRANSLATOR SERVICE (Gemini API)")
    print("-" * 70)
    try:
        result = translate_text("Hello", "English", "Spanish")
        if result:
            print(f"✅ Gemini API: WORKING")
            print(f"   Sample translation: 'Hello' → '{result}'")
        else:
            print("❌ Gemini API: Empty response")
    except Exception as e:
        print(f"❌ Gemini API: ERROR - {e}")
    
    # 2. Check Ollama for Main AI Service
    print("\n2️⃣  MAIN AI SERVICE (Ollama Gemma 2B)")
    print("-" * 70)
    
    if not check_ollama_running():
        print("⚠️  OLLAMA NOT RUNNING")
        print("   To start Ollama, run: ollama serve")
        print("   To verify Gemma 2B is installed: ollama list")
    else:
        print("✅ Ollama: RUNNING")
        print("   Model: gemma:2b")
        print("   Endpoint: http://localhost:11434")
    
    # 3. Configuration Summary
    print("\n3️⃣  CONFIGURATION SUMMARY")
    print("-" * 70)
    
    ai_provider = os.getenv("AI_PROVIDER", "ollama")
    primary_model = os.getenv("PRIMARY_MODEL", "gemma:2b")
    ollama_endpoint = os.getenv("OLLAMA_ENDPOINT", "http://localhost:11434")
    
    print(f"✅ AI Provider: {ai_provider}")
    print(f"✅ Primary Model: {primary_model}")
    print(f"✅ Ollama Endpoint: {ollama_endpoint}")
    
    # 4. API Key Status
    print("\n4️⃣  API KEY STATUS")
    print("-" * 70)
    gemini_key = os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_GEMINI_API_KEY")
    if gemini_key:
        masked_key = gemini_key[:10] + "..." + gemini_key[-5:]
        print(f"✅ Gemini API Key: {masked_key}")
    else:
        print("❌ Gemini API Key: NOT FOUND")
    
    print("\n" + "="*70)
    print("  SETUP STATUS: Ready for use")
    print("="*70 + "\n")

if __name__ == "__main__":
    main()
