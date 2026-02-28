# 🚀 AI Model Switcher - Quick Cheatsheet

## Fastest Way to Change AI Model

### Option 1: Edit .env File (Easiest)

```bash
# Edit your .env file, change this line:
PRIMARY_MODEL=gpt-4o

# To one of these options:
PRIMARY_MODEL=gpt-4          # Most advanced
PRIMARY_MODEL=gpt-4o         # Best overall (RECOMMENDED)
PRIMARY_MODEL=gpt-4o-mini    # Cheap & fast
PRIMARY_MODEL=gpt-3.5-turbo  # Cheapest
PRIMARY_MODEL=claude-3-opus-20240229         # Best reasoning
PRIMARY_MODEL=claude-3-sonnet-20240229       # Balanced Claude
PRIMARY_MODEL=claude-3-haiku-20240307        # Fast Claude
PRIMARY_MODEL=gemini-pro     # Google model
```

Then restart server:
```bash
python -m backend.main
```

---

## Which Model to Use?

### 👑 BEST OVERALL
```
gpt-4o
- Excellent quality
- Fast responses
- Good prices
- RECOMMENDED FOR MOST USERS
```

### 💎 MOST ADVANCED
```
gpt-4
- Highest quality
- Complex reasoning
- Expensive
- Best for advanced students
```

### ⚡ FASTEST & CHEAPEST
```
gpt-4o-mini
- Very fast
- Low cost
- Good quality
- Great for large scale education
```

### 🧠 BEST FOR REASONING
```
claude-3-opus-20240229
- Best for complex problems
- Excellent at reasoning
- Good for math/science
- Anthropic model
```

### 💰 BUDGET OPTION
```
gpt-3.5-turbo
- Cheapest OpenAI
- Still good quality
- Very fast
```

---

## Model Comparison Matrix

```
Speed:      gpt-3.5-turbo > gpt-4o-mini > gpt-4o > gpt-4 > claude-3-opus
Quality:    gpt-4 > claude-3-opus > gpt-4o > gpt-4o-mini > gpt-3.5-turbo
Cost:       gpt-3.5-turbo < gpt-4o-mini < gpt-4o < claude-ops < gpt-4

EDUCATION:  gpt-4o (best balance) ⭐⭐⭐⭐⭐
```

---

## API Cost Per 1M Tokens (Input)

```
Very Cheap:    gpt-3.5-turbo ($0.50)
Cheap:         gpt-4o-mini ($0.15)
Medium:        gpt-4o ($5.00)
Expensive:     gpt-4 ($30.00)
```

---

## Setup Required

### 1. Get API Key
```
OpenAI:    https://platform.openai.com/api-keys
Anthropic: https://console.anthropic.com/
Google:    https://makersuite.google.com/app/apikey
```

### 2. Add to .env
```bash
OPENAI_API_KEY=sk_your_key_here
ANTHROPIC_API_KEY=sk_ant_your_key_here
GOOGLE_API_KEY=your_google_key_here
```

### 3. Set in .env
```bash
PRIMARY_MODEL=gpt-4o
```

### 4. Restart
```bash
python -m backend.main
```

---

## Using in Python Code

### Install (if needed)
```bash
# For Claude (Anthropic)
pip install anthropic

# For Gemini (Google)
pip install google-generativeai

# For Llama (Meta)
pip install together
```

### Quick Switch
```python
from backend.model_switcher import (
    use_gpt4,
    use_gpt4o,
    use_gpt4o_mini,
    use_claude_opus,
    use_claude_sonnet,
    use_gemini
)

# Use one:
use_gpt4o()           # ⭐ Recommended
use_gpt4()            # Most advanced
use_gpt4o_mini()      # Fastest/cheapest
use_claude_opus()     # Best reasoning
```

### Get Recommended
```python
from backend.model_switcher import get_best_model_for

get_best_model_for("professional")  # gpt-4
get_best_model_for("fast")          # gpt-4o-mini
get_best_model_for("budget")        # gpt-3.5-turbo
get_best_model_for("best")          # gpt-4o
get_best_model_for("reasoning")     # claude-3-opus-20240229
get_best_model_for("coding")        # gpt-4
```

---

## Recommended Setups

### For K-12 Education
```bash
PRIMARY_MODEL=gpt-4o-mini
# Fast, cheap, good quality
```

### For College Students
```bash
PRIMARY_MODEL=gpt-4o
# Best balance of quality and cost
```

### For Professional Training
```bash
PRIMARY_MODEL=gpt-4
# Highest quality
```

### For Large Scale (Many Students)
```bash
PRIMARY_MODEL=gpt-4o-mini
# Low cost per student
```

### For Complex Reasoning
```bash
PRIMARY_MODEL=claude-3-opus-20240229
# Best for math, physics, logic
```

---

## Check Current Model

### In Terminal
```bash
grep PRIMARY_MODEL .env
```

### In Python
```python
from backend.config import PRIMARY_MODEL
print(PRIMARY_MODEL)
```

### In Code
```python
from backend.model_switcher import ModelManager
m = ModelManager()
print(m.get_current_model())
```

---

## Troubleshooting

### Getting errors?
1. Check API key is in .env
2. Check model name is spelled correctly
3. Check you have internet connection
4. Restart server

### Too slow?
Use: `gpt-4o-mini` or `gpt-3.5-turbo`

### Too expensive?
Use: `gpt-4o-mini` or `gpt-3.5-turbo`

### Quality not good?
Use: `gpt-4` or `claude-3-opus-20240229`

---

## Files to Know About

| File | Purpose |
|------|---------|
| `.env` | Your configuration (API keys & model choice) |
| `.env.example` | Template with all options |
| `backend/ai_models.py` | All available models |
| `backend/model_switcher.py` | Code to change models |
| `backend/config.py` | Current configuration |
| `HOW_TO_USE_PROFESSIONAL_AI_MODELS.md` | Full guide |

---

## One-Line Commands

```bash
# Change to GPT-4o (recommended)
sed -i 's/PRIMARY_MODEL=.*/PRIMARY_MODEL=gpt-4o/' .env && python -m backend.main

# Change to cheapest
sed -i 's/PRIMARY_MODEL=.*/PRIMARY_MODEL=gpt-4o-mini/' .env && python -m backend.main

# Change to most advanced
sed -i 's/PRIMARY_MODEL=.*/PRIMARY_MODEL=gpt-4/' .env && python -m backend.main

# Change to Claude (reasoning)
sed -i 's/PRIMARY_MODEL=.*/PRIMARY_MODEL=claude-3-opus-20240229/' .env && python -m backend.main
```

---

## Summary

✅ **Edit .env** → Change PRIMARY_MODEL line
✅ **Restart server** → python -m backend.main
✅ **Done!** The AI will now use the new model

**That's it!**

---

## Quick Decision Tree

```
Do you need:
├─ Best quality?           → Use gpt-4
├─ Best balance?           → Use gpt-4o ⭐
├─ Fastest response?       → Use gpt-4o-mini
├─ Cheapest?              → Use gpt-3.5-turbo
├─ Best reasoning?        → Use claude-3-opus
├─ Balanced Claude?       → Use claude-3-sonnet
└─ Cost doesn't matter?   → Use gpt-4
```

---

**Questions? See: HOW_TO_USE_PROFESSIONAL_AI_MODELS.md** 📖
