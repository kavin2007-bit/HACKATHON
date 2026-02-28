# ✅ Adaptive Learning AI - Complete Setup Guide

## 🎓 Project Overview
This is an **AI-powered Education Platform** that provides:
- Personalized learning experiences
- Adaptive content delivery based on learning speed
- Real-time learning profile detection
- Professional-grade AI models (GPT-4, Claude, etc.)

---

## 🚀 Quick Setup (5 minutes)

### Step 1: Get an API Key (Choose One)

#### **Option A: OpenAI GPT-4o (RECOMMENDED ⭐)**
**Best for:** Fast, accurate, and cost-effective education AI

1. Go to: https://platform.openai.com/api-keys
2. Sign up or log in (requires credit card)
3. Click "Create new secret key"
4. Copy the key (starts with `sk_`)
5. **Save it safely** - you won't see it again!

**Estimated monthly cost:**
- For students: $5-20/month (depending on usage)
- Free tier: $5 credits for 3 months

---

#### **Option B: Anthropic Claude 3 (Alternative)**
**Best for:** Advanced reasoning and complex explanations

1. Go to: https://console.anthropic.com/
2. Sign up and create an API key
3. Copy your key (starts with `sk-ant-`)
4. Add to .env as: `ANTHROPIC_API_KEY=sk-ant-xxx`

---

#### **Option C: Free Alternative - LLaMA 2 (For Testing)**
**Best for:** Testing without spending money

1. Use Hugging Face: https://huggingface.co/spaces
2. Use Replicate: https://replicate.com/ (free tier available)
3. Instructions in the `.env.example` file

---

### Step 2: Create .env File

Create a file named `.env` in the project root: `d:\AMD\adaptive-edu-ai\.env`

**Add this content:**

```ini
# ====================================
# ADAPTIVE LEARNING AI CONFIGURATION
# ====================================

# PRIMARY AI MODEL (Choose one)
# Recommended: gpt-4o (fast and powerful for education)
PRIMARY_MODEL=gpt-4o

# Fallback models (optional)
SECONDARY_MODEL=gpt-4o-mini
TERTIARY_MODEL=gpt-3.5-turbo

# ====== API KEYS (Required) ======

# OpenAI API Key (for GPT-4, GPT-4o models)
# Get from: https://platform.openai.com/api-keys
OPENAI_API_KEY=sk_your_actual_api_key_here

# Optional: Anthropic API Key (for Claude models)
# Get from: https://console.anthropic.com/
# ANTHROPIC_API_KEY=sk-ant-your_key_here

# ====== MODEL PARAMETERS ======
MAX_TOKENS=2000
TEMPERATURE=0.7
TOP_P=0.9

# ====== FEATURE FLAGS ======
ENABLE_MODEL_FALLBACK=true
USE_MODEL_ROTATION=false
ENABLE_WEB_SEARCH=true
ENABLE_PLAGIARISM_CHECK=true

# ====== DATABASE ======
DATABASE_URL=sqlite:///./adaptive_learning.db
VECTOR_DB_PATH=data/vector_index

# ====== LEARNING CONFIGURATION ======
DEFAULT_LEVEL=intermediate
CONFIDENCE_THRESHOLD=0.6
```

---

### Step 3: Replace Your API Key

In the `.env` file, replace:
```
OPENAI_API_KEY=sk_your_actual_api_key_here
```

With your actual key:
```
OPENAI_API_KEY=sk-proj-abc123...xyz789
```

**⚠️ IMPORTANT:** Never share your API key with anyone!

---

### Step 4: Install Dependencies

Open PowerShell in the project folder and run:

```powershell
pip install -r requirements_comprehensive.txt
```

---

### Step 5: Start the Backend

```powershell
cd d:\AMD\adaptive-edu-ai
python -m uvicorn backend.main:app --reload --host localhost --port 8000  # use localhost for local access (0.0.0.0 to bind all interfaces)
```

You should see:
```
INFO:     Uvicorn running on http://127.0.0.1:8000
```

---

### Step 6: Open the Frontend

Open your browser and go to:
```
http://localhost:8000
```

You should see the Adaptive Learning AI interface!

---

## 🎓 What You Can Now Do

1. **Ask any educational question** about:
   - Mathematics (Algebra, Geometry, Calculus)
   - Programming (Python, Java, JavaScript, C++)
   - Sciences (Physics, Chemistry, Biology)
   - Languages (English, Spanish, French, Hindi)
   - History, Geography, Economics, etc.

2. **Get adaptive explanations** tailored to:
   - Your learning speed (slow/medium/fast)
   - Your vocabulary level (beginner/intermediate/advanced)
   - Your learning style (visual/auditory/kinesthetic)

3. **Track your progress** with:
   - Learning profile detection
   - Question difficulty tracking
   - Adaptation metrics

---

## 🐛 Troubleshooting

### Issue: "OpenAI API is not configured"
**Solution:** 
- Make sure your `.env` file exists in project root
- Check that `OPENAI_API_KEY=sk_...` is correct
- Restart the backend server

### Issue: Backend won't start
**Solution:**
```powershell
# Install missing packages
pip install fastapi uvicorn openai pydantic python-dotenv

# Try running again
python -m uvicorn backend.main:app --reload
```

### Issue: Frontend shows "Make sure the AI server is running"
**Solution:**
- Check backend is running on port 8000
- In browser console (F12), check for CORS errors
- Restart both backend and browser

### Issue: API costs too high
**Solution:**
- Use `gpt-4o-mini` in `.env` instead of `gpt-4o` (cheaper)
- Use `gpt-3.5-turbo` for even lower costs
- Set `MAX_TOKENS=1000` instead of 2000

---

## 📊 API Endpoints Available

### Health Check
- `GET /health` - Check if server is running
- `GET /` - Open web interface

### Learning Endpoints
- `POST /ask` - Ask any educational question
- `POST /analyze-learning-speed` - Detect your learning pace
- `POST /adaptive-explanation` - Get personalized explanation
- `POST /curriculum` - Get subject curriculum
- `POST /quiz` - Generate quiz questions
- `POST /hint` - Get learning hints

### Full API Documentation
Once running, visit: http://localhost:8000/docs

---

## 💡 Model Comparison

| Model | Speed | Cost | Quality | Best For |
|-------|-------|------|---------|----------|
| **gpt-4o** ⭐ | Fast | Medium | Excellent | Overall education (RECOMMENDED) |
| gpt-4 | Slow | High | Best | Advanced topics |
| gpt-4o-mini | Very Fast | Low | Good | Quick answers, budget |
| gpt-3.5-turbo | Fastest | Lowest | Good | Testing, low budget |
| claude-3-opus | Medium | High | Excellent | Complex reasoning |

---

## 🔒 API Key Safety Tips

1. **Never** share your API key in:
   - GitHub commits
   - Email
   - Chat applications
   - Screenshots

2. **Always** keep `.env` in `.gitignore`:
   ```
   # Add to .gitignore
   .env
   .env.local
   *.key
   *.secret
   ```

3. **If key is compromised:**
   - Go to https://platform.openai.com/api-keys
   - Delete the compromised key
   - Create a new one
   - Update `.env` file

---

## 📞 Support Links

- **OpenAI Support:** https://help.openai.com/
- **OpenAI Pricing:** https://openai.com/pricing/
- **FastAPI Documentation:** https://fastapi.tiangolo.com/
- **Project Docs:** See `README.md` and `API_REFERENCE.md`

---

## ✅ Next Steps

1. ✅ Set up `.env` with your API key
2. ✅ Start the backend server
3. ✅ Open http://localhost:8000 in browser
4. ✅ Ask your first question!
5. ✅ Watch the AI adapt to your learning speed

**Happy Learning! 🎓👊**
