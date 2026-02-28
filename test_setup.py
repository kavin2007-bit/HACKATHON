#!/usr/bin/env python3
"""
Adaptive Learning AI - Complete Setup & Test Script
Tests all components and validates the setup
"""

import os
import sys
import json
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

def print_header(text):
    print("\n" + "="*70)
    print(f"  {text}")
    print("="*70)

def print_success(text):
    print(f"✅ {text}")

def print_error(text):
    print(f"❌ {text}")

def print_warning(text):
    print(f"⚠️  {text}")

def print_info(text):
    print(f"ℹ️  {text}")

# ============================================================================
# TEST 1: Environment Setup
# ============================================================================

def test_env_setup():
    print_header("TEST 1: Environment Setup")
    
    env_file = project_root / ".env"
    
    if not env_file.exists():
        print_error(".env file not found!")
        print_info("Creating .env file with setup instructions...")
        return False
    
    print_success(f".env file found at {env_file}")
    
    # Check for API key
    try:
        from dotenv import load_dotenv  # type: ignore[import]
    except ImportError:
        load_dotenv = None  # type: ignore[assignment]

    if load_dotenv:
        load_dotenv(env_file)
    else:
        print_warning("python-dotenv not installed; environment variables may not be loaded")
    
    api_key = os.getenv("OPENAI_API_KEY")
    
    if not api_key or api_key == "sk_your_actual_openai_api_key_here":
        print_error("OPENAI_API_KEY not set or is placeholder")
        print_warning("Please update .env with your actual API key")
        print_info("Get it from: https://platform.openai.com/api-keys")
        return False
    
    if not api_key.startswith("sk-"):
        print_error("API key doesn't look like a valid OpenAI key (should start with 'sk-')")
        return False
    
    print_success(f"OpenAI API key found: {api_key[:20]}...")
    return True

# ============================================================================
# TEST 2: Python Dependencies
# ============================================================================

def test_dependencies():
    print_header("TEST 2: Python Dependencies")
    
    required_packages = {
        "fastapi": "FastAPI Web Framework",
        "uvicorn": "ASGI Server",
        # openai omitted per user request
        "pydantic": "Data Validation",
        "dotenv": "Environment Variables",
    }
    
    all_installed = True
    
    for package, description in required_packages.items():
        try:
            __import__(package)
            print_success(f"{package} - {description}")
        except ImportError:
            print_error(f"{package} - {description} NOT INSTALLED")
            all_installed = False
    
    if not all_installed:
        print_warning("\nInstall missing packages with:")
        print("  pip install -r requirements.txt")
    
    return all_installed

# ============================================================================
# TEST 3: Backend Configuration
# ============================================================================

def test_backend_config():
    print_header("TEST 3: Backend Configuration")
    
    try:
        from backend.config import (
            PRIMARY_MODEL, MODEL, MAX_TOKENS, 
            OPENAI_API_KEY, TEMPERATURE
        )
        
        print_success(f"Primary Model: {PRIMARY_MODEL}")
        print_success(f"Model Alias: {MODEL}")
        print_success(f"Max Tokens: {MAX_TOKENS}")
        print_success(f"Temperature: {TEMPERATURE}")
        print_success(f"API Key Configured: {bool(OPENAI_API_KEY)}")
        
        return True
    except Exception as e:
        print_error(f"Failed to load backend config: {str(e)}")
        return False

# ============================================================================
# TEST 4: OpenAI Connection
# ============================================================================

def test_openai_connection():
    print_header("TEST 4: OpenAI Connection")
    
    try:
        from backend.config import OPENAI_API_KEY, PRIMARY_MODEL
        try:
            from openai import OpenAI  # type: ignore[import]
        except ImportError:
            OpenAI = None  # type: ignore[assignment]
        
        if OpenAI is None:
            raise ImportError("openai package not available")
        
        if not OPENAI_API_KEY:
            print_error("OPENAI_API_KEY not set")
            return False
        
        print_info("Initializing OpenAI client...")
        client = OpenAI(api_key=OPENAI_API_KEY)
        
        print_info(f"Testing connection with model: {PRIMARY_MODEL}")
        
        response = client.chat.completions.create(
            model=PRIMARY_MODEL,
            messages=[
                {
                    "role": "user",
                    "content": "Hello! This is a test. Just respond with 'Connected!' and nothing else."
                }
            ],
            max_tokens=100,
            temperature=0.5
        )
        
        answer = response.choices[0].message.content.strip()
        print_success(f"OpenAI Connection Successful!")
        print_success(f"Response: {answer}")
        return True
        
    except ImportError as ie:
        print_warning(f"OpenAI package unavailable: {ie}")
        print_warning("Skipping OpenAI connection test.")
        return False
    except Exception as e:
        print_error(f"OpenAI Connection Failed: {str(e)}")
        print_warning("Check your API key and ensure you have credits")
        return False

# ============================================================================
# TEST 5: AI Model Test
# ============================================================================

def test_ai_model():
    print_header("TEST 5: AI Model - Education Question")
    
    try:
        from backend.ai.general_ai import general_answer
        
        print_info("Testing AI with education question...")
        
        result = general_answer(
            "Explain what photosynthesis is for beginners",
            level="beginner"
        )
        
        if result.get("error"):
            print_error(f"AI Error: {result.get('message')}")
            return False
        
        print_success("AI Response Generated!")
        print_info(f"Confidence: {result.get('confidence', 'N/A')}")
        print_info(f"Answer preview (first 200 chars):")
        answer_preview = result.get('answer', '')[:200]
        print(f"  {answer_preview}...")
        
        return True
        
    except Exception as e:
        print_error(f"AI Model Test Failed: {str(e)}")
        import traceback
        traceback.print_exc()
        return False

# ============================================================================
# TEST 6: API Endpoints
# ============================================================================

def test_api_endpoints():
    print_header("TEST 6: API Endpoints")
    
    try:
        from backend.main import app
        
        print_info("Checking FastAPI app...")
        
        # Get all routes
        routes = [
            route.path for route in app.routes 
            if hasattr(route, 'path') and route.path.startswith('/')
        ]
        
        important_endpoints = [
            "/health",
            "/ask",
            "/analyze-learning-speed",
            "/adaptive-explanation",
        ]
        
        print_success(f"Found {len(routes)} API endpoints")
        
        for endpoint in important_endpoints:
            if endpoint in routes:
                print_success(f"  {endpoint}")
            else:
                print_warning(f"  {endpoint} - NOT FOUND")
        
        return True
        
    except Exception as e:
        print_error(f"API Endpoint Check Failed: {str(e)}")
        return False

# ============================================================================
# Main Test Runner
# ============================================================================

def main():
    print("\n")
    print("╔" + "="*68 + "╗")
    print("║" + " "*68 + "║")
    print("║" + "  🎓 ADAPTIVE LEARNING AI - SETUP & TEST SUITE".center(68) + "║")
    print("║" + "    Complete AI Platform for Education & Skilling".center(68) + "║")
    print("║" + " "*68 + "║")
    print("╚" + "="*68 + "╝")
    
    results = {}
    
    # Run all tests
    results["Environment Setup"] = test_env_setup()
    results["Dependencies"] = test_dependencies()
    results["Backend Config"] = test_backend_config()
    results["OpenAI Connection"] = test_openai_connection()
    results["AI Model"] = test_ai_model()
    results["API Endpoints"] = test_api_endpoints()
    
    # Print summary
    print_header("TEST SUMMARY")
    
    passed = sum(1 for v in results.values() if v)
    total = len(results)
    
    for test_name, result in results.items():
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{status}  {test_name}")
    
    print("\n" + "="*70)
    print(f"Results: {passed}/{total} tests passed")
    print("="*70)
    
    if passed == total:
        print_success("All tests passed! Your AI platform is ready to use!")
        print_info("Start the backend with:")
        print("  python -m uvicorn backend.main:app --reload")
        print_info("Then open: http://localhost:8000")
        return 0
    else:
        print_error(f"{total - passed} test(s) failed. Check errors above.")
        return 1

if __name__ == "__main__":
    sys.exit(main())
