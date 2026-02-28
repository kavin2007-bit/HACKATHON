# Ollama Integration Guide - Replace OpenAI with Local Models

This document explains how to use **Ollama** (local AI models) instead of OpenAI to avoid quota/billing issues.

## What Changed

Your adaptive-edu-ai backend now uses **Ollama as the primary AI provider** by default to avoid OpenAI quota errors (Error 429).

### Key Changes:
- ✅ **Primary provider**: Ollama (local) — no API key needed, no quota limits
- ✅ **Fallback providers**: OpenAI, Gemini (optional, if configured)
- ✅ **New modules**: `backend/ai/ollama_client.py`, `backend/ai/chat_ai.py` (simplified)
- ✅ **Config updated**: Default `AI_PROVIDER=ollama`, `PRIMARY_MODEL=phi3:mini`

---

## Prerequisites

### Step 1: Install Ollama

1. Download Ollama from: https://ollama.com
2. Install and start the Ollama server:

```bash
ollama serve
```

You should see:
```
serving on 127.0.0.1:11434
```

### Step 2: Pull a Model

In a new terminal, pull a model:

```bash
# Recommended: phi3:mini (fast, lightweight, ~2GB)
ollama pull phi3:mini

# Or try llama3.1:8b (more capable, ~4GB)
ollama pull llama3.1:8b

# Or mistral (fast and good quality, ~4GB)
ollama pull mistral
```

Check available models:
```bash
ollama list
```

---

## Environment Variables

Create or update your `.env` file:

```.env
# Ollama Configuration (PRIMARY)
AI_PROVIDER=ollama
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_MODEL=phi3:mini

# Optional: Keep OpenAI key for fallback (not required)
# OPENAI_API_KEY=your_key_here
```

---

## Starting the Backend

### Option A: Direct Python (Recommended)

```powershell
cd d:\AMD\adaptive-edu-ai
python -m backend.main
```

or

```powershell
python backend/main.py
```

### Option B: Using Uvicorn

```powershell
cd d:\AMD\adaptive-edu-ai
python -m uvicorn backend.main:app --reload --host localhost --port 8000
```

### Option C: Using start.bat

```powershell
cd d:\AMD\adaptive-edu-ai
scripts\create_conda_env.bat  # if using Conda
start.bat  # or directly: .\start.bat
```

---

## API Endpoints

### Simple Chat (New!)

```bash
# Example: Ask a question
curl -X POST "http://localhost:8000/chat?prompt=What is machine learning?"

# Response:
{
  "reply": "Machine learning is a subset of AI where..."
}
```

### ChatGPT-like Question Endpoint

```bash
curl -X POST "http://localhost:8000/chat/ask" \
  -H "Content-Type: application/json" \
  -d '{
    "question": "What is Python?",
    "use_search": true
  }'
```

### ChatGPT-like Conversation

```bash
curl -X POST "http://localhost:8000/chat/conversation" \
  -H "Content-Type: application/json" \
  -d '{
    "messages": [
      {"role": "user", "content": "Hello!"},
      {"role": "assistant", "content": "Hi, how can I help?"},
      {"role": "user", "content": "What is AI?"}
    ]
  }'
```

---

## Frontend URLs

Once the backend is running:

- **Home**: http://localhost:8000/
- **Education Platform**: http://localhost:8000/education-platform.html
- **Simple Chat**: http://localhost:8000/simple_chat.html
- **Chat Interface**: http://localhost:8000/chat.html
- **API Docs**: http://localhost:8000/docs

---

## Troubleshooting

### 1. "Connection refused" / "Cannot connect to Ollama"

**Problem**: Ollama server is not running

**Solution**:
```bash
# Start Ollama (will run on port 11434 by default)
ollama serve
```

### 2. "Model not found"

**Problem**: The model specified in `.env` doesn't exist

**Solution**:
```bash
# Pull the model first
ollama pull phi3:mini
# or
ollama pull llama3.1:8b

# Verify installed models
ollama list
```

### 3. "Timeout" / Slow responses

**Problem**: Model inference is taking too long

**Solution**:
- Use a smaller model: `ollama pull phi3:mini` instead of llama2
- Increase timeout in `.env`:
  ```
  OLLAMA_TIMEOUT=180
  ```
- Check your system resources (RAM, GPU)

### 4. Port 8000 already in use

**Problem**: Another app is using port 8000

**Solution**: Set a different port:
```bash
export PORT=8001
python backend/main.py
```

---

## Model Comparison

| Model | Size | Speed | Quality | Memory | Best For |
|-------|------|-------|---------|--------|----------|
| **phi3:mini** ⭐ | 2GB | Very Fast | Good | 1GB RAM | Quick responses, low-end devices |
| llama3.1:8b | 4GB | Medium | Excellent | 8GB RAM | Balanced, recommended for education |
| mistral | 4GB | Fast | Good | 4GB RAM | General purpose |
| neural-chat | 3GB | Fast | Good | 3GB RAM | Conversations |

**Recommended**: `phi3:mini` for most users, `llama3.1:8b` for better quality if you have 8GB+ RAM.

---

## Configuration Reference

### Environment Variables

```bash
# AI Provider (primary)
AI_PROVIDER=ollama                              # Use Ollama (default)
OLLAMA_BASE_URL=http://localhost:11434        # Ollama API endpoint
OLLAMA_MODEL=phi3:mini                         # Model to use
OLLAMA_TIMEOUT=120                             # Request timeout in seconds

# Optional: Fallback providers (if keys are set)
OPENAI_API_KEY=sk_...
GOOGLE_GEMINI_API_KEY=...

# Server
HOST=localhost                                 # Server address
PORT=8000                                      # Server port

# Model parameters
MAX_TOKENS=2000
TEMPERATURE=0.7
```

---

## Switching Back to OpenAI (if needed)

To use OpenAI again:

1. Set your API key in `.env`:
   ```
   OPENAI_API_KEY=sk_...
   ```

2. Change config:
   ```
   AI_PROVIDER=openai
   PRIMARY_MODEL=gpt-4o-mini
   ```

3. Restart the backend.

---

## Performance Tips

1. **For better speed**: Use `phi3:mini` or `neural-chat`
2. **For better quality**: Use `llama3.1:8b` (requires more RAM)
3. **For CPU-only systems**: Use `phi3:mini` (optimized for CPU)
4. **For GPU systems**: Ollama will auto-detect and use GPU (NVIDIA CUDA, Metal for Mac)

---

## Getting Help

1. Check Ollama documentation: https://ollama.com
2. List available models: https://ollama.com/library
3. Backend logs: Check terminal output for error messages
4. API docs: Visit http://localhost:8000/docs while server is running

---

## Summary

✅ **You now have**:
- Local AI inference (no quota limits)
- No API key needed for Ollama
- Fast responses with small models
- Fallback to OpenAI/Gemini if configured
- ChatGPT-like API endpoints

**Next step**: Start Ollama, pull a model, and run the backend!

```powershell
# Terminal 1: Start Ollama
ollama serve

# Terminal 2-3: Pull a model
ollama pull phi3:mini

# Terminal 4: Start backend
cd d:\AMD\adaptive-edu-ai
python backend/main.py
# or: python -m uvicorn backend.main:app --reload
```

**Then open**: http://localhost:8000/

Enjoy! 🚀
