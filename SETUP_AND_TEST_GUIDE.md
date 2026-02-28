# 🚀 Adaptive Learning AI - Complete Setup & Testing Guide

## 📋 Table of Contents
1. [Initial Setup](#initial-setup)
2. [Getting API Keys](#getting-api-keys)
3. [Installation](#installation)
4. [Running the Application](#running-the-application)
5. [Testing](#testing)
6. [Troubleshooting](#troubleshooting)
7. [Features & Examples](#features--examples)

---

## 🎯 Initial Setup

### What You'll Need
- **Python 3.8+** (Check: `python --version`)
- **Windows PowerShell or CMD**
- **An OpenAI API Key** (Free tier available)
- **5-10 minutes** of setup time

### Verify Python Installation
```powershell
# Check Python version
python --version

# Check pip is working
pip --version
```

---

## 🔑 Getting API Keys

### ⭐ **Option 1: OpenAI GPT-4o (RECOMMENDED)**

**Why?** Fast, accurate, cost-effective for education. Perfect for students.

#### Step-by-Step:

1. **Go to OpenAI Signup:**
   - Visit: https://platform.openai.com/signup
   - Sign up with email (or use Google/Microsoft account)

2. **Get Free Credits:**
   - New accounts get $5 free credits for 3 months
   - No credit card needed initially

3. **Verify Email & Phone:**
   - Check your email for verification link
   - Complete phone verification if asked

4. **Create API Key:**
   - Go to: https://platform.openai.com/api-keys
   - Click "Create new secret key"
   - Copy the key (looks like: `sk-proj-abc123...xyz789`)
   - **Save it somewhere safe** - shown only once!

5. **Add to `.env`:**
   - Find: `d:\AMD\adaptive-edu-ai\.env`
   - Replace this line:
     ```ini
     OPENAI_API_KEY=sk_your_actual_openai_api_key_here
     ```
   - With your actual key:
     ```ini
     OPENAI_API_KEY=sk-proj-abc123...xyz789
     ```

**Pricing:** $0.005 per 1K input tokens + $0.015 per 1K output tokens
- **For education:** ~$0.01-0.05 per question
- **Free tier:** 3 months × $5 = enough for 1000+ questions

---

### **Option 2: Anthropic Claude (Alternative)**

**Why?** Excellent reasoning, good for complex explanations.

1. Go to: https://console.anthropic.com/
2. Sign up (requires credit card upfront)
3. Create an API key
4. Add to `.env`:
   ```ini
   ANTHROPIC_API_KEY=sk-ant-your_key_here
   PRIMARY_MODEL=claude-3-sonnet-20240229
   ```

---

### **Option 3: Google Gemini (Budget)**

**Why?** Good free tier with generous limits.

1. Go to: https://makersuite.google.com/app/apikey
2. Click "Create API key"
3. Add to `.env`:
   ```ini
   GOOGLE_API_KEY=your_key_here
   PRIMARY_MODEL=gemini-pro
   ```

---

## 📦 Installation

### Step 1: Open PowerShell
```powershell
# Navigate to project folder
cd d:\AMD\adaptive-edu-ai

# Verify you're in the right place
pwd  # Should show: d:\AMD\adaptive-edu-ai
```

### Step 2: Verify .env is Set Up
```powershell
# Check if .env file exists
Test-Path .env

# View the .env file
Get-Content .env | head -20
```

**Expected output should show your OPENAI_API_KEY is set**

### Step 3: Install Dependencies
```powershell
# Install all required packages
pip install -r requirements.txt

# This may take 2-5 minutes depending on internet speed
```

**Verify installation:**
```powershell
# Test if FastAPI installed
python -c "import fastapi; print(f'FastAPI version: {fastapi.__version__}')"

# Test if OpenAI installed
python -c "import openai; print(f'OpenAI version: {openai.__version__}')"
```

---

## 🏃 Running the Application

### Step 1: Start the Backend Server

```powershell
# Navigate to project root
cd d:\AMD\adaptive-edu-ai

# Start the FastAPI server
python -m uvicorn backend.main:app --reload --host localhost --port 8000  # or 0.0.0.0 to accept external connections
```

**Expected output:**
```
INFO:     Uvicorn running on http://127.0.0.1:8000
```

### Step 2: Open the Frontend

In your web browser, go to:
```
http://localhost:8000
```

You should see the **Adaptive Learning AI** interface with:
- Purple gradient background
- Title: "🎓 Adaptive Learning AI"
- Chat message area
- Input field to ask questions

### Step 3: Test with Your First Question

Try asking:
```
What is the Pythagorean theorem?
```

**What should happen:**
1. Your question appears on the right (blue)
2. You see "typing..." indicator
3. AI response appears on the left with explanation
4. Bottom shows your detected learning profile:
   - Speed: MEDIUM
   - Vocabulary: beginner/intermediate/advanced
   - Example count: 2
   - Reading time: ~2 min

---

## ✅ Testing Guide

### Test 1: Basic Functionality

**Test:** Ask different types of questions

```
# Programming question
"Explain Python decorators with examples"

# Math question  
"How do I solve quadratic equations?"

# Science question
"What is photosynthesis?"

# Open-ended
"Tell me about recursion"
```

**Expected:** Each gets an auto-adapted response based on your pace.

---

### Test 2: Learning Speed Detection

**Instructions:**
1. Ask a simple question quickly (e.g., "What is 2+2?")
2. Watch the "Speed" indicator
3. Ask a complex question slowly
4. Watch the "Speed" change

**Expected:** The AI should detect:
- **Fast learners:** Get concise answers with technical terms
- **Slow learners:** Get detailed answers with simple language
- **Medium learners:** Balanced approach

---

### Test 3: Vocabulary Level Detection

**Instructions:**
1. Use simple words: "Tell me about atoms"
2. Then use complex words: "Elucidate the atomic structure utilizing quantum mechanics"

**Expected:** AI adapts vocabulary complexity accordingly.

---

### Test 4: API Health Check

Open browser and go to:
```
http://localhost:8000/health
```

**Expected response:**
```json
{
  "status": "healthy",
  "version": "2.0.0",
  "features": [
    "AI Learning Assistant",
    "Subject Identification",
    ...
  ]
}
```

---

### Test 5: API Documentation

Go to:
```
http://localhost:8000/docs
```

You'll see interactive API documentation where you can:
- See all available endpoints
- Test endpoints directly
- View request/response formats

---

## 🐛 Troubleshooting

### ❌ Problem: "OpenAI API is not configured"

**Cause:** Missing or incorrect API key

**Solution:**
```powershell
# 1. Check if .env file exists
Test-Path .env

# 2. Check if OPENAI_API_KEY is set correctly
Select-String "OPENAI_API_KEY=" .env

# 3. Ensure no spaces around the equals sign
# ✅ Correct: OPENAI_API_KEY=sk_...
# ❌ Wrong: OPENAI_API_KEY = sk_...

# 4. Verify the key format (should start with sk_)
# 5. Restart the backend server
```

---

### ❌ Problem: "Backend server not responding / Connection refused"

**Cause:** Backend server not running on port 8000

**Solution:**
```powershell
# 1. Make sure backend is running
# You should see in PowerShell:
# INFO:     Uvicorn running on http://127.0.0.1:8000

# 2. Check if port 8000 is in use
netstat -ano | findstr :8000

# 3. If port is in use, stop that process:
# Kill-Process -ProcessName python

# 4. Try different port if needed:
python -m uvicorn backend.main:app --port 8001
# Then open browser to http://localhost:8001

# 5. Check Windows Firewall isn't blocking:
# Windows Defender Firewall > Allow app > Python
```

---

### ❌ Problem: "Module not found" or "ImportError"

**Cause:** Missing dependencies

**Solution:**
```powershell
# Reinstall all requirements
pip install --upgrade pip
pip install -r requirements.txt --force-reinstall

# Verify important packages
python -c "import fastapi, openai, pydantic; print('All imports OK')"
```

---

### ❌ Problem: "Module 'backend' not found"

**Cause:** Not running from correct directory

**Solution:**
```powershell
# MUST be in the project root for imports to work
cd d:\AMD\adaptive-edu-ai
python -m uvicorn backend.main:app --reload
```

---

### ❌ Problem: API costs too much

**Solution:** Reduce costs in `.env`

```ini
# Option 1: Use cheaper model
PRIMARY_MODEL=gpt-4o-mini  # 90% cheaper than gpt-4o

# Option 2: Reduce max tokens
MAX_TOKENS=1000  # Default was 2000

# Option 3: Use gpt-3.5-turbo (cheapest)
PRIMARY_MODEL=gpt-3.5-turbo

# Estimated costs per question:
# gpt-4o-mini: ~$0.0005-$0.0015
# gpt-3.5-turbo: ~$0.0001-$0.0005
```

---

## 🎓 Features & Examples

### Feature 1: Adaptive Content Delivery

The AI automatically adjusts:
- **Explanation length** (concise vs detailed)
- **Examples** (2 quick examples vs 5+ detailed ones)
- **Technical language** (simple vs advanced terminology)
- **Breaking down topics** (high-level vs step-by-step)

**Example:**

**Fast Learner Asked:** "What's recursion?"
```
Response: Recursion is when a function calls itself to break a problem 
into smaller subproblems, with a base case to stop.

def factorial(n):
    return 1 if n <= 1 else n * factorial(n - 1)
```

**Slow Learner Asked Same:** "What's recursion?"
```
Response: Recursion is a technique where a function calls itself.
Think of it like looking in a mirror looking at a mirror.

A recursive function has:
1. A function that calls itself
2. A base case (when to stop)

Example:
def count_down(n):
    if n == 0:           # BASE CASE: Stop here
        return
    print(n)             # Do something
    count_down(n - 1)    # Call itself with smaller number
```

---

### Feature 2: Multi-Subject Support

Works for all major subjects:

```
Mathematics:    Algebra, Geometry, Calculus, Statistics, etc.
Programming:    Python, Java, JavaScript, C++, etc.
Science:        Physics, Chemistry, Biology, Environmental, etc.
Languages:      English, Spanish, French, German, etc.
Humanities:     History, Geography, Economics, Civics, etc.
```

**Try asking:**
```
"Explain derivatives in calculus"
"How do I write a loop in Python?"
"What are photosynthesis steps?"
```

---

### Feature 3: Learning Path Creation

Get personalized learning paths:

```
POST /learning-path
{
    "subject": "Python Programming",
    "current_level": "beginner",
    "goals": "Learn web development"
}
```

**Returns:** Step-by-step learning plan with timeline.

---

### Feature 4: Quiz Generation

Generate practice quizzes:

```
POST /quiz
{
    "subject": "Mathematics",
    "topic": "Quadratic Equations",
    "difficulty": "intermediate",
    "num_questions": 5
}
```

**Returns:** 5 quiz questions with multiple choice answers.

---

## 📚 API Endpoints Quick Reference

```
GET    /                           Open web interface
GET    /health                     Health check
GET    /docs                       Interactive API docs

POST   /ask                        Ask any question
POST   /analyze-learning-speed     Detect learning pace
POST   /adaptive-explanation       Get adapted response
POST   /curriculum                 Get subject curriculum
POST   /learning-path              Create learning path
POST   /quiz                       Generate quiz questions
POST   /hint                       Get learning hints
POST   /explain-code               Explain programming code
POST   /study-plan                 Create study plan
```

---

## 🎉 Success Checklist

✅ Python 3.8+ installed
✅ OpenAI API key obtained
✅ `.env` file created with API key
✅ Requirements installed (`pip install -r requirements.txt`)
✅ Backend running (`python -m uvicorn backend.main:app --reload`)
✅ Frontend accessible (http://localhost:8000)
✅ First question asked successfully
✅ Learning profile detected and shown
✅ AI response customized to your pace

---

## 📞 Need Help?

1. **Check logs:** Backend PowerShell shows detailed errors
2. **API Docs:** http://localhost:8000/docs
3. **Known Issues:** See TROUBLESHOOTING section above
4. **OpenAI Help:** https://help.openai.com/
5. **FastAPI Docs:** https://fastapi.tiangolo.com/

---

**You're all set! 🚀 Happy learning! 🎓**
