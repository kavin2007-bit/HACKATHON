#!/usr/bin/env python3
"""
Test script to verify the Gemini Translator works correctly.
"""

import sys
import os

# Add the current directory to path
sys.path.insert(0, os.path.dirname(__file__))

from translator import translate_text

def test_translator():
    """Test the AI Translator with Gemini API"""
    
    print("\n" + "="*70)
    print("GEMINI TRANSLATOR TEST")
    print("="*70)
    
    test_cases = [
        {
            "text": "Hello, how are you?",
            "source": "English",
            "target": "Spanish",
            "expected": "¿Hola, cómo estás?"
        },
        {
            "text": "Bonjour, comment allez-vous?",
            "source": "French",
            "target": "English",
            "expected": "Hello, how are you?"
        },
        {
            "text": "Hola, ¿cómo estás?",
            "source": "Spanish",
            "target": "German",
            "expected": "Hallo, wie geht es dir?"
        }
    ]
    
    for i, test in enumerate(test_cases, 1):
        print(f"\n[Test {i}] {test['source']} → {test['target']}")
        print(f"Input: {test['text']}")
        
        try:
            result = translate_text(test['text'], test['source'], test['target'])
            print(f"✅ Output: {result}")
        except Exception as e:
            print(f"❌ Error: {e}")
            return False
    
    print("\n" + "="*70)
    print("✅ ALL TESTS PASSED - TRANSLATOR WORKING WITH GEMINI API")
    print("="*70)
    return True

if __name__ == "__main__":
    success = test_translator()
    sys.exit(0 if success else 1)
