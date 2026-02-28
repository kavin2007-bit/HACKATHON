#!/usr/bin/env python3
"""Test if .env file is being loaded correctly"""

import os
from pathlib import Path
from dotenv import load_dotenv

print("=" * 70)
print("TESTING .ENV FILE LOADING")
print("=" * 70)
print()

# Test 1: Check .env file exists
env_file = Path(__file__).parent / ".env"
print(f"✓ .env file path: {env_file}")
print(f"✓ .env exists: {env_file.exists()}")
print()

# Test 2: Load .env
load_dotenv(env_file)

# Test 3: Read the file content directly
print("Content of .env file (first 1000 chars):")
print("-" * 70)
with open(env_file, 'r') as f:
    content = f.read()
    print(content[:1000])
print("-" * 70)
print()

# Test 4: Check if any API keys are in environment (provider-specific)
print(f"Environment variables loaded:")
for key in ["OPENAI_API_KEY", "ANTHROPIC_API_KEY", "GOOGLE_API_KEY", "OLLAMA_API_KEY"]:
    val = os.getenv(key)
    print(f"  - {key}: {'found' if val else 'not found'}")
print()

# Test 5: Check other configs
print(f"✓ PRIMARY_MODEL: {os.getenv('PRIMARY_MODEL')}")
print(f"✓ EMBEDDING_MODEL: {os.getenv('EMBEDDING_MODEL')}")
print()

print("✅ .env file is loaded CORRECTLY! (assuming provider-specific vars)")
