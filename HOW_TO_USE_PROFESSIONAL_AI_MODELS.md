# 🤖 Professional AI Models Configuration Guide

## Overview

Your Adaptive Learning AI now supports multiple professional AI models from different providers:
- **OpenAI** (GPT-4, GPT-4o, GPT-3.5-turbo)
- **Anthropic** (Claude 3 Opus, Sonnet, Haiku)
- **Google** (Gemini Pro)
- **Meta** (Llama 2)

---

## 📊 Model Comparison

### Tier 1: Professional Models (Recommended for Education)

| Model | Provider | Speed | Cost | Best For | Context |
|-------|----------|-------|------|----------|---------|
| **GPT-4o** ⭐ | OpenAI | Medium | Medium | **Best Overall** | 128K |
| GPT-4 | OpenAI | Slow | High | Advanced Students | 8K |
| GPT-4 Turbo | OpenAI | Medium | High | Long Documents | 128K |
| Claude 3 Opus | Anthropic | Slow | High | Complex Reasoning | 200K |
| Claude 3 Sonnet | Anthropic | Medium | Medium | Balanced | 200K |
| Gemini Pro | Google | Medium | Medium | Multimodal | 32K |

### Tier 2: Standard Models (Cost-Effective)

| Model | Provider | Speed | Cost | Best For | Context |
|-------|----------|-------|------|----------|---------|
| GPT-4o-mini | OpenAI | Fast | Low | **Default Choice** | 128K |
| GPT-3.5-turbo | OpenAI | Very Fast | Very Low | Budget Conscious | 4K |
| Claude 3 Haiku | Anthropic | Fast | Low | Quick Answers | 200K |

---

## 🚀 Quick Start: How to Switch Models

### Method 1: Using .env File (Recommended)

Edit your `.env` file and change `PRIMARY_MODEL`:

```bash
# For professional quality (best for education)
PRIMARY_MODEL=gpt-4o

# For most advanced
PRIMARY_MODEL=gpt-4

# For budget-friendly
PRIMARY_MODEL=gpt-4o-mini

# For complex reasoning
PRIMARY_MODEL=claude-3-opus-20240229

# For balanced Claude
PRIMARY_MODEL=claude-3-sonnet-20240229
```

Then restart the server:
```bash
python -m backend.main
```

### Method 2: Using Model Switcher in Code

```python
from backend.model_switcher import (
    use_gpt4,
    use_gpt4o,
    use_gpt4o_mini,
    use_claude_opus,
    use_claude_sonnet,
    use_gemini
)

# Switch to GPT-4o (recommended)
use_gpt4o()

# Switch to GPT-4 (most advanced)
use_gpt4()

# Switch to cheap option
use_gpt4o_mini()

# Switch to Claude (best reasoning)
use_claude_opus()
```

### Method 3: Get Recommended Model for Use Case

```python
from backend.model_switcher import get_best_model_for

# Get best model for specific task
model = get_best_model_for("coding")      # Returns: gpt-4
model = get_best_model_for("fast")        # Returns: gpt-4o-mini
model = get_best_model_for("professional") # Returns: gpt-4
model = get_best_model_for("reasoning")   # Returns: claude-3-opus-20240229
```

---

## 📚 Recommendations by Use Case

### For Student Education

```
🎓 Beginner Students      → gpt-4o-mini (cheap, fast)
🎓 Intermediate Students  → gpt-4o (best balance)
🎓 Advanced Students      → gpt-4 (most powerful)
```

### For Different Subjects

```
💻 Coding Education       → gpt-4 or gpt-4o
📐 Mathematics            → claude-3-opus (best reasoning)
📖 Essay Writing          → claude-3-sonnet (nuanced)
🔬 Science Explanations   → gpt-4o (balanced)
🌍 General Knowledge      → gpt-4o-mini (cheapest)
```

### By Performance Needs

```
⚡ SPEED Priority        → gpt-4o-mini or gpt-3.5-turbo
💬 Quality Priority      → gpt-4 or claude-3-opus
💰 Budget Priority       → gpt-3.5-turbo or gpt-4o-mini
🎯 Balanced              → gpt-4o or claude-3-sonnet
```

---

## 💳 Cost Comparison (Approximate)

### Input Costs per 1M tokens

| Model | Price | Relative Cost |
|-------|-------|---------------|
| GPT-3.5-turbo | $0.50 | 🟢 Very Cheap |
| GPT-4o-mini | $0.15 | 🟢 Cheap |
| Gemini Pro | $0.50 | 🟢 Cheap |
| Claude 3 Haiku | $0.25 | 🟢 Cheap |
| GPT-4o | $5.00 | 🟡 Medium |
| Claude 3 Sonnet | $3.00 | 🟡 Medium |
| GPT-4 Turbo | $10.00 | 🔴 Expensive |
| GPT-4 | $30.00 | 🔴 Very Expensive |
| Claude 3 Opus | $15.00 | 🔴 Expensive |

**Recommendation:** Start with `gpt-4o` for best value in education.

---

## 📋 Setup Instructions

### Step 1: Get API Keys

You'll need API keys from the provider(s) you want to use:

**OpenAI (GPT models)**
```
1. Go to: https://platform.openai.com/api-keys
2. Create API key
3. Add to .env: OPENAI_API_KEY=sk_...
```

**Anthropic (Claude models)**
```
1. Go to: https://console.anthropic.com/
2. Create API key
3. Add to .env: ANTHROPIC_API_KEY=sk_ant_...
```

**Google (Gemini)**
```
1. Go to: https://makersuite.google.com/app/apikey
2. Create API key
3. Add to .env: GOOGLE_API_KEY=...
```

### Step 2: Update .env File

```bash
# Edit your .env file with your API keys and preferred model

# Set primary model (one of the supported models)
PRIMARY_MODEL=gpt-4o

# Add your API keys
OPENAI_API_KEY=sk_your_key_here
ANTHROPIC_API_KEY=sk_ant_your_key_here
GOOGLE_API_KEY=your_google_key_here
```

### Step 3: Install Additional Libraries (If Needed)

```bash
# For Anthropic Claude models:
pip install anthropic

# For Google Gemini:
pip install google-generativeai

# For Meta Llama:
pip install together
```

### Step 4: Restart Server

```bash
cd d:\AMD\adaptive-edu-ai
python -m backend.main
```

---

## 🛠️ Code Examples

### Example 1: Switch to Different Models

```python
from backend.model_switcher import ModelManager

manager = ModelManager()

# Check current model
print(f"Current model: {manager.get_current_model()}")

# Switch to GPT-4
manager.set_model("gpt-4")

# Switch to Claude
manager.set_model("claude-3-opus-20240229")

# Get model info
info = manager.get_model_info()
print(f"Model: {info['name']}")
print(f"Provider: {info['provider']}")
print(f"Best for: {info['best_for']}")
```

### Example 2: Use Different Models for Different Questions

```python
from backend.model_switcher import ModelManager

manager = ModelManager()

# For complex math problems, use Claude (best reasoning)
def answer_math_question(question):
    manager.set_model("claude-3-opus-20240229")
    # ... get response ...

# For coding, use GPT-4
def answer_coding_question(question):
    manager.set_model("gpt-4")
    # ... get response ...

# For simple questions, use GPT-4o-mini (cheap)
def answer_simple_question(question):
    manager.set_model("gpt-4o-mini")
    # ... get response ...
```

### Example 3: List All Models

```python
from backend.model_switcher import show_all_models, show_recommended_models

# Show all available models
show_all_models()

# Show recommended by use case
show_recommended_models()

# Get models by provider
from backend.model_switcher import ModelManager
manager = ModelManager()
openai_models = manager.list_models_by_provider("OpenAI")
anthropic_models = manager.list_models_by_provider("Anthropic")
```

### Example 4: Integration with Your Chat

```python
# In your backend/main.py or router.py

from backend.model_switcher import ModelManager, create_model_client
from backend.config import PRIMARY_MODEL

# Initialize manager
model_manager = ModelManager()

# Get the client for current model
client, model_name = create_model_client(PRIMARY_MODEL)

# Use it in your API endpoint
@app.post("/ask")
def ask_ai(request: QueryRequest):
    # Get AI client
    client, model_name = create_model_client()
    
    # Use model-specific client
    # Response generation code...
    
    return response
```

---

## 🔍 Checking What Model is Active

### In .env File
```bash
cat .env | grep PRIMARY_MODEL
# Output: PRIMARY_MODEL=gpt-4o
```

### In Python Code
```python
from backend.config import PRIMARY_MODEL
print(f"Active model: {PRIMARY_MODEL}")

from backend.model_switcher import ModelManager
manager = ModelManager()
print(f"Current: {manager.get_current_model()}")
```

### In API Response
All responses include the model used:
```json
{
  "answer": "...",
  "model_used": "gpt-4o",
  "tokens_used": 150
}
```

---

## 🎯 Recommended Setup for Education

### For K-12 Education (Budget Conscious)
```bash
PRIMARY_MODEL=gpt-4o-mini
SECONDARY_MODEL=gpt-3.5-turbo
ENABLE_MODEL_FALLBACK=true
```

### For College Level (Quality Focused)
```bash
PRIMARY_MODEL=gpt-4o
SECONDARY_MODEL=gpt-4
ENABLE_MODEL_FALLBACK=true
```

### For Professional Training (Best Quality)
```bash
PRIMARY_MODEL=gpt-4
SECONDARY_MODEL=claude-3-opus-20240229
ENABLE_MODEL_FALLBACK=true
```

### For Mixed Subjects
```bash
PRIMARY_MODEL=gpt-4o
USE_MODEL_ROTATION=true
# Routes different questions to different models
```

---

## ⚠️ Troubleshooting

### Error: "API key not configured"

**Solution:** Make sure you have the API key in your `.env` file:
```bash
# Check what's in .env
grep OPENAI_API_KEY .env

# If empty, add it:
echo "OPENAI_API_KEY=sk_your_key" >> .env
```

### Error: "Model not available"

**Solution:** Check if the model name is correct:
```python
from backend.model_switcher import show_all_models
show_all_models()  # See all valid model names
```

### Slow Responses

**Solution:** Switch to a faster model:
```bash
PRIMARY_MODEL=gpt-4o-mini
# or
PRIMARY_MODEL=gpt-3.5-turbo
```

### High Costs

**Solution:** Use a cheaper model:
```bash
PRIMARY_MODEL=gpt-4o-mini
# or
PRIMARY_MODEL=gpt-3.5-turbo
```

---

## 📞 Support

- **All Models:** `http://localhost:8000/docs` - API documentation
- **List Models:** `python -m backend.model_switcher` - Shows all models
- **.env Template:** `.env.example` - Model configuration template

---

## 🎓 What This Means for Your AI

✅ **Professional Quality:** Use GPT-4 or Claude for advanced students
✅ **Cost Effective:** Use GPT-3.5-turbo or GPT-4o-mini for budget
✅ **Fast Responses:** Switch to gpt-4o-mini or gpt-3.5-turbo
✅ **Best Reasoning:** Use Claude 3 Opus for complex concepts
✅ **Flexibility:** Switch models on the fly
✅ **Fallback:** Automatic switching if primary model fails

---

**Your Adaptive Learning AI now supports professional-grade models from leading providers!** 🚀
