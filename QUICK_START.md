# ⚡ Quick Reference Card - Adaptive Learning AI

## 🚀 Get Started in 5 Minutes

### Step 1️⃣: Get OpenAI API Key (2 min)
```
1. Go to: https://platform.openai.com/api-keys
2. Sign up or log in
3. Click "Create new secret key"
4. Copy the key (starts with sk-)
5. Save it! You won't see it again
```

### Step 2️⃣: Add Key to Configuration (1 min)
**File**: `d:\AMD\adaptive-edu-ai\.env`

Find this line:
```
OPENAI_API_KEY=sk_your_actual_openai_api_key_here
```

Replace with your actual key:
```
OPENAI_API_KEY=sk-proj-abc123xyz789...
```

### Step 3️⃣: Install Dependencies (1 min)
**PowerShell:**
```powershell
cd d:\AMD\adaptive-edu-ai
pip install -r requirements.txt
```

### Step 4️⃣: Start Backend (1 min)
**PowerShell:**
```powershell
python -m uvicorn backend.main:app --reload
```

You should see:
```
INFO: Uvicorn running on http://0.0.0.0:8000
```

### Step 5️⃣: Open Website (instant)
**Browser:**
```
http://localhost:8000
```

---

## ✅ Test Everything Works

### Run Test Suite:
```powershell
python test_setup.py
```

### Manual Test:
1. Open: http://localhost:8000
2. Type: "What is photosynthesis?"
3. Click: Send
4. ✅ You should see AI response!

---

## 💰 Cost Breakdown

| Model | Speed | Cost | When to Use |
|-------|-------|------|------------|
| **gpt-4o** ⭐ | ⚡⚡⚡ | $0.005/1K tokens | Best for education |
| gpt-4o-mini | ⚡⚡⚡⚡ | $0.00015/1K tokens | Budget learning |
| gpt-4 | ⚡ | $0.03/1K tokens | Most powerful |

**Typical costs:**
- Simple question: $0.001 (less than 1¢)
- Complex question: $0.005 (about 1¢)
- 1000 questions: $1-5

---

## 🎯 Supported AI Models

### Primary (Main) Models
```
PRIMARY_MODEL=gpt-4o              # ⭐⭐⭐ RECOMMENDED
PRIMARY_MODEL=gpt-4               # ⭐⭐⭐⭐⭐ Most powerful
PRIMARY_MODEL=gpt-4o-mini         # $ Cheapest
PRIMARY_MODEL=gpt-3.5-turbo        # $ Testing
```

### Fallback Models (Automatic)
```
SECONDARY_MODEL=gpt-4o-mini       # Used if primary fails
TERTIARY_MODEL=gpt-3.5-turbo       # Last resort
```

---

## 📚 What You Can Ask

### Programming
```
✅ "Explain recursion for beginners"
✅ "How do loops work in Python?"
✅ "Debug this code: [code]"
```

### Math
```
✅ "Solve this equation step by step"
✅ "Explain the quadratic formula"
✅ "How does trigonometry work?"
```

### Science
```
✅ "What is photosynthesis?"
✅ "Explain quantum mechanics"
✅ "How does DNA work?"
```

### Languages
```
✅ "Teach me Spanish verbs"
✅ "Explain English grammar"
✅ "How to pronounce French?"
```

---

## 🔧 Configuration File Locations

| File | Purpose | Location |
|------|---------|----------|
| `.env` | API keys & settings | `d:\AMD\adaptive-edu-ai\.env` |
| `config.py` | Backend config | `d:\AMD\adaptive-edu-ai\backend\config.py` |
| `index.html` | Frontend UI | `d:\AMD\adaptive-edu-ai\frontend\index.html` |
| `main.py` | Backend server | `d:\AMD\adaptive-edu-ai\backend\main.py` |

---

## 🆘 Quick Troubleshooting

| Problem | Solution |
|---------|----------|
| "API not configured" | Check `.env` has `OPENAI_API_KEY=sk-...` |
| "Module not found" | Run: `pip install -r requirements.txt` |
| "Connection refused" | Check backend is running on port 8000 |
| "High costs" | Use `gpt-4o-mini` instead of `gpt-4o` |
| "Slow responses" | Reduce `MAX_TOKENS=1000` in `.env` |

---

## 📊 API Endpoints

### Main Endpoints
```
GET  /                           # Open frontend (http://localhost:8000)
GET  /health                     # Check if server is running
GET  /docs                       # Interactive API docs
POST /ask                        # Ask any question
POST /analyze-learning-speed     # Detect learning pace
POST /adaptive-explanation       # Personalized explanation
```

### Full List
See: http://localhost:8000/docs (when backend is running)

---

## 🎯 Features You Get

✅ **Personalized Learning** - AI adapts to your pace
✅ **30+ Subjects** - Math, Science, Programming, Languages, etc.
✅ **Learning Speed Detection** - Slow/Medium/Fast automatic detection
✅ **Adaptive Content** - Different explanations for different learners
✅ **Quiz Generation** - Create practice quizzes
✅ **Code Explanation** - Line-by-line code analysis
✅ **Learning Paths** - Personalized curricula

---

## 🔐 Security Checklist

- ✅ Keep `.env` file safe (don't commit to GitHub)
- ✅ Never share your API key
- ✅ Add `.env` to `.gitignore`
- ✅ If key leaks, delete it and create new one
- ✅ Use environment variables in production

---

## 📱 Frontend Features

### What You See
- 📊 Learning speed detection (SLOW/MEDIUM/FAST)
- 📈 Vocabulary level tracking (beginner/intermediate/advanced)
- ✍️ Real-time typing animation
- 🎨 Beautiful purple theme
- 📱 Mobile responsive design
- ⚙️ Adaptive content display

### How It Works
1. You type a question
2. Frontend sends to backend
3. Backend calls OpenAI API
4. AI responds based on learning profile
5. Frontend displays with animation

---

## 💡 Pro Tips

### Tip 1: Better Answers
```
❌ Bad:   "What is photosynthesis?"
✅ Good:  "Explain photosynthesis for a high school student"
```

### Tip 2: Cost Control
```
# Cheaper:
PRIMARY_MODEL=gpt-4o-mini

# Faster response:
MAX_TOKENS=1000
```

### Tip 3: Testing
```powershell
# Run test suite
python test_setup.py

# Test specific endpoint
curl http://localhost:8000/health
```

---

## 🔗 Useful Links

| Link | Purpose |
|------|---------|
| https://platform.openai.com/api-keys | Get API key |
| https://platform.openai.com/pricing | Check pricing |
| http://localhost:8000 | Your app |
| http://localhost:8000/docs | API docs |
| https://fastapi.tiangolo.com/ | FastAPI docs |

---

## ✅ Checklist

- [ ] Get OpenAI API key from https://platform.openai.com/api-keys
- [ ] Add key to `.env` file
- [ ] Run: `pip install -r requirements.txt`
- [ ] Run: `python -m uvicorn backend.main:app --reload`
- [ ] Open: http://localhost:8000 in browser
- [ ] Type a question and press Send
- [ ] See AI response with learning profile

---

## 🎓 You're Ready!

Your Adaptive Learning AI platform is configured, tested, and ready to use!

**Next step:** Open http://localhost:8000 and ask your first question! 🚀

---

**Questions?** See `COMPLETE_SETUP_GUIDE.md` for detailed guide.
**Want to test?** Run: `python test_setup.py`
**Ready to contribute?** Check `CONTRIBUTING.md`
