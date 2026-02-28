# 🎓 Adaptive Education AI - Complete Setup Guide

## Overview
This is a professional AI-powered education platform that uses **GPT-4o** and **Claude 3** to provide personalized, adaptive learning experiences. The system detects each student's learning speed and adjusts explanations, examples, and pacing accordingly.

## ✨ Key Features
- 🤖 **Professional AI Models**: GPT-4o, Claude 3 Sonnet, GPT-4o Mini
- 📊 **Adaptive Learning**: Detects slow/medium/fast learners automatically
- 🎯 **Personalized Content**: Adjusts vocabulary and explanation depth
- 🔄 **Model Fallback**: Switches between providers if one fails
- 🎨 **Beautiful UI**: Modern, responsive chat interface
- 📚 **15+ Subjects**: Math, Science, Programming, Languages, and more

## 🚀 Quick Start (Windows)

### Step 1: Get Your API Key
1. Visit [OpenAI API Keys](https://platform.openai.com/api-keys)
2. Sign up or log in
3. Click "Create new secret key"
4. Copy the key (starts with `sk-`)

### Step 2: Create .env Configuration
1. Navigate to the project folder: `d:\AMD\adaptive-edu-ai`
2. Edit `.env\.env` file
3. Replace this line:
   ```
   OPENAI_API_KEY=sk_your_openai_api_key_here
   ```
   With your actual key:
   ```
   OPENAI_API_KEY=sk_proj_abc123xyz789
   ```

### Step 3: Start the Application
Double-click `start.bat` (Windows) or run:
```bash
bash start.sh  # Linux/Mac
```

### Step 4: Open in Browser
Once you see:
```
Uvicorn running on http://localhost:8000
```

Open your browser and visit:
- **Frontend**: http://localhost:8000/
- **API Docs**: http://localhost:8000/docs

---

## 📋 File Structure

```
adaptive-edu-ai/
├── .env/.env                    ← Your configuration (API keys)
├── start.bat                    ← Windows startup script
├── start.sh                     ← Linux/Mac startup script
│
├── backend/
│   ├── main.py                  ← Main FastAPI application
│   ├── config.py                ← Configuration management
│   ├── ai/
│   │   ├── education_ai.py       ← NEW: Professional AI integration
│   │   ├── adaptive_speed.py    ← Adaptive learning engine
│   │   └── ...other modules
│   ├── api/
│   ├── database/
│   └── learning/
│
├── frontend/
│   ├── index.html               ← Web interface (UPDATED)
│   ├── package.json
│   └── src/
│
└── requirements_fixed.txt       ← Python dependencies (UPDATED)
```

---

## 🔧 API Endpoints

### 1. Ask Any Question
**POST** `/ask`
```json
{
  "question": "How does photosynthesis work?",
  "level": "intermediate"
}
```
Response includes automatic learning speed detection and personalized explanation.

### 2. Analyze Learning Speed
**POST** `/analyze-learning-speed`
```json
{
  "question": "Explain recursion in simple terms",
  "response_time_seconds": 2.5
}
```

### 3. Get Adaptive Explanation
**POST** `/adaptive-explanation`
```json
{
  "question": "What is machine learning?",
  "learning_speed": "medium",
  "vocabulary_level": "intermediate"
}
```

### 4. Interactive API Docs
Visit: **http://localhost:8000/docs**

---

## 🤖 AI Models Available

### OpenAI Models (Recommended)
| Model | Speed | Cost | Best For |
|-------|-------|------|----------|
| **gpt-4o** | Fast | Medium | Best balance for education |
| gpt-4o-mini | Very Fast | Low | Budget-friendly |
| gpt-4 | Slow | High | Advanced reasoning |
| gpt-3.5-turbo | Very Fast | Very Low | Simple questions |

### Anthropic Models (Optional)
| Model | Speed | Cost | Best For |
|-------|-------|------|----------|
| claude-3-opus | Slow | High | Complex problems |
| claude-3-sonnet | Medium | Medium | General education |
| claude-3-haiku | Very Fast | Low | Quick responses |

### Switch Models
Edit `.env/.env`:
```
PRIMARY_MODEL=gpt-4o              # Change to any model above
SECONDARY_MODEL=gpt-4o-mini       # Fallback model
```

---

## 🎯 Understanding Adaptive Learning

### Learning Speed Detection
The system automatically detects student learning pace by analyzing:
- Question length and complexity
- Technical terminology used
- Clarifying words ("simple", "basics", "explain")
- Advanced indicators ("prove", "derive", "optimize")

### Adaptation Levels

**SLOW Learners** receive:
- Extended, detailed explanations
- 3-4 real-world examples
- Step-by-step breakdown
- Simple vocabulary
- Visual aids recommendations

**MEDIUM Learners** receive:
- Clear, balanced explanations
- 2 examples
- Standard vocabulary
- Key points highlighted

**FAST Learners** receive:
- Concise, direct explanations
- 1 sophisticated example
- Technical vocabulary
- Advanced concepts introduced

---

## 🐛 Troubleshooting

### ❌ "Rate Limited" or "Exceeded Token Usage"
- Wait 1 minute before trying again
- Check your OpenAI account for usage limits
- Upgrade your plan if needed

### ❌ "OpenAI API Key not configured"
1. Make sure `.env/.env` file exists
2. Check API key starts with `sk_` or `sk-`
3. Verify no extra spaces around the key
4. Restart the application

### ❌ "Connection refused on localhost:8000"
1. Make sure `start.bat` is running (you should see Uvicorn output)
2. Port 8000 might be in use - close other applications
3. Try: `netstat -ano | findstr :8000` (Windows)

### ❌ "Failed to analyze learning speed"
- Backend server may not be running
- Check that no errors appear in the console
- Try refreshing the page

### ❌ Frontend shows "Error" message
1. Open browser console (F12 → Console tab)
2. Check error messages
3. Verify backend is running
4. Check `.env/.env` API key

---

## 💡 Tips for Best Results

1. **Use GPT-4o** for best education quality
2. **Ask specific questions** for better answers
3. **Let the system learn** - more questions = better adaptation
4. **Check the learning profile** shown after each response
5. **Use for learning**, not homework completion

---

## 🔒 Security Notes

- **Never share your API keys** publicly
- Keep `.env/.env` file private (use `.gitignore`)
- Use environment variables in production
- Monitor your OpenAI usage for unexpected charges
- Always use HTTPS in production

---

## 📚 Educational Use Cases

✓ Tutoring students
✓ Explaining difficult concepts
✓ Generating practice problems
✓ Subject-specific guidance
✓ Homework help (with guardrails against cheating)
✓ Learning path recommendations
✓ Quiz generation

❌ Not for:
✗ Providing direct homework answers
✗ Academic dishonesty assistance
✗ Bypass plagiarism detection

---

## 📞 Support

### Common Issues
- **Q**: How do I get more tokens?
- **A**: Check your OpenAI plan. Free tier has usage limits.

- **Q**: Can I use Claude instead of GPT-4o?
- **A**: Yes! Set `PRIMARY_MODEL=claude-3-sonnet-20240229`

- **Q**: Is this expensive to run?
- **A**: GPT-4o Mini costs ~$0.0015 per 1000 tokens (very cheap)

### Documentation
- FastAPI: https://fastapi.tiangolo.com/
- OpenAI API: https://platform.openai.com/docs/
- Anthropic API: https://docs.anthropic.com/

---

## 📝 Configuration Reference

See `.env/.env` for all available settings:
- `PRIMARY_MODEL` - Main AI model to use
- `MAX_TOKENS` - Maximum response length
- `TEMPERATURE` - Creativity level (0.0-1.0)
- `HOST` - Server address
- `PORT` - Server port (set via env; default 8000). If 8000 is already in use the backend will automatically attempt the next port and log a warning.
- `DEBUG` - Development mode

---

## ✅ Quick Checklist

- [ ] Python 3.9+ installed
- [ ] OpenAI API key obtained
- [ ] `.env/.env` file created with API key
- [ ] Dependencies installed (`requirements_fixed.txt`)
- [ ] Backend running (`start.bat`)
- [ ] Frontend accessible at `localhost:8000`
- [ ] Can ask a question and get response
- [ ] Learning profile displays correctly

---

## 🎓 You're all set! Start learning! 

Visit **http://localhost:8000/** and ask any educational question.

The AI will detect your learning pace and adapt responses automatically.

---

**Happy Learning! 📚✨**
