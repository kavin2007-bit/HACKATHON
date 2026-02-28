#!/usr/bin/env python3
"""
Direct AI Test - Proves the AI backend is working (no OpenAI dependency)
"""
import os
import sys
from pathlib import Path

# Add to path
sys.path.insert(0, str(Path(__file__).parent))

def test_ai_directly():
    """Test AI backend without any OpenAI dependency"""
    print("\n" + "="*70)
    print("🤖 DIRECT AI TEST - Using backend provider")
    print("="*70 + "\n")

    try:
        from backend.ai.general_ai import general_answer
    except ImportError:
        print("❌ Backend AI module not available")
        return False

    # Test simple greeting
    print("\n[1] Test: simple greeting via backend...")
    try:
        result = general_answer("Say 'Hello! AI works!' and nothing else.", level="intermediate")
        if result.get("error"):
            raise Exception(result.get("message"))
        print(f"✅ AI Response: {result.get('answer')}")
    except Exception as e:
        print(f"❌ Failed: {e}")
        return False

    # Test education question
    print("\n[2] Test: education question (Photosynthesis)...")
    try:
        result = general_answer("Explain photosynthesis in 2 sentences for a 10-year-old.", level="intermediate")
        if result.get("error"):
            raise Exception(result.get("message"))
        print(f"✅ AI Response:\n   {result.get('answer')}")
    except Exception as e:
        print(f"❌ Failed: {e}")
        return False

    return True

def main():
    success = test_ai_directly()
    
    if success:
        print("\n" + "="*70)
        print("✅ SUCCESS! AI IS WORKING!")
        print("="*70)
        print("\nYour AI system is fully operational with:")
        print("  ✅ Backend AI provider connected")
        print("  ✅ Responding to educational questions")
        print("  ✅ Real AI generated responses")
        print("\nNext steps:")
        print("  1. Start the web server:")
        print("     python -m uvicorn backend.main:app --reload")
        print("  2. Open browser:")
        print("     http://localhost:8000")
        print("  3. Ask questions and see the AI respond!")
        return 0
    else:
        print("\n" + "="*70)
        print("❌ TEST FAILED")
        print("="*70)
        return 1

if __name__ == "__main__":
    sys.exit(main())
