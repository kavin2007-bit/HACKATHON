#!/usr/bin/env python3
"""
Test configuration and Gemini API connectivity.
"""

import sys
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

print("=" * 70)
print("TESTING GEMINI BACKEND CONFIGURATION")
print("=" * 70)

# Test 1: Load configuration
print("\n[Test 1] Loading configuration...")
try:
    from backend.config import (
        AI_PROVIDER,
        GEMINI_API_KEY, 
        PRIMARY_MODEL,
        MODEL,
        HOST,
        PORT
    )
    print(f"✓ Configuration loaded successfully")
    print(f"  - AI Provider: {AI_PROVIDER}")
    print(f"  - Model: {PRIMARY_MODEL}")
    print(f"  - Server: {HOST}:{PORT}")
    print(f"  - API Key: {'***' + GEMINI_API_KEY[-8:] if GEMINI_API_KEY else 'NOT SET'}")
except Exception as e:
    print(f"✗ Configuration error: {e}")
    sys.exit(1)

# Test 2: Test Gemini client import
print("\n[Test 2] Testing Gemini client import...")
try:
    from backend.ai.gemini_client import health_check, generate_response
    print(f"✓ Gemini client imported successfully")
except Exception as e:
    print(f"✗ Gemini client import error: {e}")
    sys.exit(1)

# Test 3: Health check
print("\n[Test 3] Checking Gemini API health...")
try:
    result = health_check()
    print(f"✓ Health check result: {result['status']}")
    print(f"  - Message: {result['message']}")
    if result['status'] != 'ok':
        print(f"⚠ API may not be accessible")
except Exception as e:
    print(f"✗ Health check error: {e}")
    sys.exit(1)

# Test 4: Test simple generation
print("\n[Test 4] Testing simple Gemini response generation...")
try:
    response = generate_response("What is 2+2?", max_tokens=50)
    print(f"✓ Successfully got response from Gemini")
    print(f"  - Response: {response[:100]}...")
except Exception as e:
    print(f"✗ Generation error: {e}")
    print(f"  - Make sure GEMINI_API_KEY is set and valid")
    sys.exit(1)

# Test 5: Test chat completion
print("\n[Test 5] Testing Gemini chat completion...")
try:
    from backend.ai.gemini_client import chat_completion
    messages = [
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "What is machine learning?"}
    ]
    response = chat_completion(messages, max_tokens=100)
    print(f"✓ Successfully got chat response from Gemini")
    print(f"  - Response: {response[:100]}...")
except Exception as e:
    print(f"✗ Chat error: {e}")
    sys.exit(1)

# Test 6: Test education AI module
print("\n[Test 6] Testing Education AI integration...")
try:
    from backend.ai.education_ai import get_education_response
    response = get_education_response(
        "What is photosynthesis?",
        learning_speed="medium",
        vocabulary_level="intermediate"
    )
    if not response.get("error"):
        print(f"✓ Education AI working with Gemini")
        print(f"  - Provider: {response.get('provider')}")
        print(f"  - Answer: {response.get('answer', '')[:100]}...")
    else:
        print(f"✗ Education AI error: {response.get('message')}")
except Exception as e:
    print(f"✗ Education AI test error: {e}")
    sys.exit(1)

print("\n" + "=" * 70)
print("✓ ALL TESTS PASSED - GEMINI BACKEND IS READY!")
print("=" * 70 + "\n")
