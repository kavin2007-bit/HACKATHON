# 🎓 Education AI Chat - ChatGPT-like Setup Guide

## ✅ What's Ready
- **ChatGPT-like AI** that answers any question
- **Web search** to find accurate answers
- **Beautiful chat interface** like ChatGPT
- **Supports any topic** - Math, Science, Coding, History, etc.

## 🚀 Quick Setup (2 minutes)

### Step 1: Get OpenAI API Key
1. Go to: https://platform.openai.com/api-keys
2. Click "Create new secret key"
3. Copy the key (starts with `sk_`)
4. Keep it safe!

### Step 2: Set API Key
Edit `.env/.env` file in the project root:

```
OPENAI_API_KEY=sk_YOUR_KEY_HERE
```

Replace `sk_YOUR_KEY_HERE` with your actual key from OpenAI.

### Step 3: Install Missing Packages
```powershell
cd d:\AMD\adaptive-edu-ai
pip install requests
```

### Step 4: Start the Server
```powershell
cd d:\AMD\adaptive-edu-ai
python backend/main.py
```

You should see:
```
INFO:     Uvicorn running on http://0.0.0.0:8000
```

### Step 5: Open the Chat
1. Open your browser
2. Go to: **http://localhost:8000/chat.html**
3. Ask a question!

---

## 📝 Example Questions to Try

- "What is machine learning?"
- "How do photosynthesis work?"
- "Explain quantum computing in simple terms"
- "What's the best way to learn Python programming?"
- "Tell me about the French Revolution"
- "How does DNA work?"

---

## 🔧 API Endpoints (For Developers)

### Ask a Question (Simple)
```
POST /chat/ask
{
    "question": "What is machine learning?",
    "use_search": true
}
```

**Response:**
```json
{
    "success": true,
    "question": "What is machine learning?",
    "answer": "Machine learning is a type of artificial intelligence...",
    "search_used": true,
    "model": "gpt-4o"
}
```

### Chat Conversation (Advanced)
```
POST /chat/conversation
{
    "messages": [
        {"role": "user", "content": "Hello!"},
        {"role": "assistant", "content": "Hi! How can I help?"},
        {"role": "user", "content": "What is AI?"}
    ]
}
```

### Get Info
```
GET /chat/info
```

---

## ❌ Troubleshooting

### "OPENAI_API_KEY not configured"
- Edit `.env/.env` and add your real OpenAI API key
- Make sure there are no spaces: `OPENAI_API_KEY=sk_abc123`

### "ModuleNotFoundError: No module named 'openai'"
```powershell
pip install openai
```

### "Connection refused on port 8000"
The server isn't running. Run:
```powershell
cd d:\AMD\adaptive-edu-ai
python backend/main.py
```

### "Web search not working"
- Make sure you have internet connection
- Web search works without API key (uses DuckDuckGo)
- AI responses still work even if search fails

---

## 📊 What's Different from ChatGPT

| Feature | Our AI | ChatGPT |
|---------|--------|---------|
| **Web Search** | ✓ Included | ✓ ChatGPT Plus |
| **Local/Offline** | ✓ Yes | ✗ No |
| **Education Focus** | ✓ Yes | △ General |
| **Cost** | 💰 Pay per use | 💰 $20/month |
| **Setup** | ⚡ 2 minutes | N/A |

---

## 💡 Pro Tips

1. **Free Trial**: Use OpenAI's free trial credits ($18 free)
2. **Cheaper Model**: Use `gpt-3.5-turbo` in config.py for lower costs
3. **Offline Teaching**: AI works with internet (for web search) but can work offline too
4. **Batch Questions**: Process multiple questions at once
5. **Custom Training**: Add your own educational content

---

## 🆘 Need Help?

1. Check error messages in terminal
2. Make sure .env file has your API key
3. Restart the server: `Ctrl+C` then run again
4. Try accessing http://localhost:8000/health to check if server is alive

---

**That's it! You now have a ChatGPT-like AI for education! 🎉**
