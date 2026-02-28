# Quick Start Guide - Hybrid Education AI

## 🚀 Get Started in 5 Minutes

### 1. Clone and Setup (2 minutes)

```bash
# Navigate to project directory
cd adaptive-edu-ai

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements_complete.txt
```

### 2. Configure Environment (1 minute)

```bash
# Copy example config
cp .env.example .env

# Edit .env with your API keys
# OPENAI_API_KEY=sk-your-key-here
# SERP_API_KEY=your-serpapi-key-here
```

**Get API Keys:**
- OpenAI: https://platform.openai.com/api-keys
- SerpAPI: https://serpapi.com (free tier available)

### 3. Start Server (1 minute)

```bash
# Run the application
uvicorn backend.main:app --reload

# Server running at: http://localhost:8000
```

### 4. Test the API (1 minute)

**Option A: Browser UI**
```
Open: http://localhost:8000/docs
```
You'll see interactive Swagger UI for testing endpoints.

**Option B: Command Line**
```bash
curl -X POST "http://localhost:8000/ask" \
  -H "Content-Type: application/json" \
  -d '{"question": "What is recursion?", "level": "beginner"}'
```

**Option C: Python**
```python
import requests

response = requests.post(
    "http://localhost:8000/ask",
    json={
        "question": "Explain list comprehensions in Python",
        "level": "intermediate"
    }
)

print(response.json())
```

---

## 📚 Common Use Cases

### 1. Ask a Learning Question

```bash
POST /ask
{
  "question": "What is the difference between list and tuple in Python?",
  "level": "beginner"
}
```

**Response** includes:
- Clear explanation
- Confidence score
- Learning level appropriate
- Related references

### 2. Analyze Code

```bash
POST /analyze-code
{
  "code": "def fibonacci(n):\n  if n <= 1:\n    return n\n  return fibonacci(n-1) + fibonacci(n-2)",
  "language": "python"
}
```

**Get**: Quality score, suggestions, complexity analysis

### 3. Run Code Safely

```bash
POST /execute-code
{
  "code": "print('Hello, World!')",
  "language": "python"
}
```

**Get**: Output, execution time, any errors

### 4. Generate Quiz

```bash
POST /generate-quiz
{
  "topic": "Python loops",
  "level": "intermediate",
  "num_questions": 5
}
```

**Get**: 5 practice questions with explanations

### 5. Check Plagiarism

```bash
POST /check-plagiarism
{
  "content": "Your essay text here...",
  "references": ["reference1", "reference2"]
}
```

**Get**: Plagiarism score, flagged segments, recommendations

### 6. Generate Citation

```bash
POST /generate-citation
{
  "source": {
    "author": "John Doe",
    "year": "2024",
    "title": "AI in Education",
    "url": "https://example.com"
  },
  "style": "APA"
}
```

**Get**: Formatted citation (APA, MLA, Chicago, Harvard)

---

## 🧠 Learning Levels Explained

```
Beginner       - Simple language, basic examples, step-by-step guidance
Intermediate   - Balanced depth, real-world examples, best practices  
Advanced       - Technical depth, optimization, research concepts
```

Use the level that matches the student's experience.

---

## 🔍 Debug & Troubleshoot

### Port Already in Use
```bash
# Use different port
uvicorn backend.main:app --port 8001
```

### API Key Issues
```bash
# Verify keys are set
echo $OPENAI_API_KEY
echo $SERP_API_KEY

# If empty, edit .env and restart
```

### Vector Database Not Initialized
```bash
# Optional: Pre-load syllabus
python -c "from ai.embeddings import create_embeddings_from_syllabus; \
create_embeddings_from_syllabus('data/syllabus')"
```

### Check API Health
```bash
curl http://localhost:8000/health
```

Should return:
```json
{
  "status": "healthy",
  "timestamp": "2026-02-21T10:30:00",
  "version": "1.0.0"
}
```

---

## 📊 Response Format

All responses follow this standard:

```json
{
  "answer": "The actual response content...",
  "confidence": 0.85,
  "confidence_level": "High",
  "sources": [
    {
      "title": "Source title",
      "url": "https://...",
      "relevance": "95%"
    }
  ],
  "type": "syllabus",
  "timestamp": "2026-02-21T10:30:00",
  "error": false
}
```

---

## 🎯 Best Practices

### For Students
```python
# Always specify your learning level
{
  "question": "...",
  "level": "beginner"  # Choose appropriate level
}

# Ask specific, clear questions
# ✓ "How do I test my code?"
# ✗ "I don't understand programming"

# Use for learning, not straight answers
# ✓ "Explain the algorithm step-by-step"
# ✗ "Give me the homework answer"
```

### For Teachers
```python
# Generate quizzes for review
{
  "topic": "Python functions",
  "level": "intermediate",
  "num_questions": 10
}

# Check student submissions
{
  "content": "student_essay_text...",
  "check_plagiarism": true
}

# Review code quality
{
  "code": "student_code...",
  "language": "python"
}
```

---

## 🔒 Safety Features

The system automatically:
- Filters unsafe content
- Detects plagiarism
- Prevents infinite loops (code execution timeout)
- Validates all inputs
- Logs all queries
- Provides confidence scores

**Note**: This system is designed to guide learning, not replace critical thinking.

---

## 📚 Next Steps

1. **Load Your Syllabus**
   - Place `.txt` files in `data/syllabus/`
   - Run embedding initialization

2. **Customize for Your Domain**
   - Update syllabus files
   - Adjust confidence thresholds in `.env`
   - Configure learning levels

3. **Integrate with Your Platform**
   - Use REST API endpoints
   - Add authentication layer
   - Connect to LMS

4. **Monitor Performance**
   - Check logs in terminal
   - Review response quality
   - Track user satisfaction

---

## 🆘 Getting Help

### Documentation
- Full guide: `README_COMPLETE.md`
- Implementation details: `IMPLEMENTATION_COMPLETE.md`
- API docs: `http://localhost:8000/docs`

### Common Questions

**Q: Can I use this offline?**
A: Currently requires OpenAI API. Use ollama for local LLM.

**Q: How do I add more syllabus content?**
A: Add `.txt` files to `data/syllabus/` and reinitialize embeddings.

**Q: Can I change the learning levels?**
A: Yes, modify `ai/adaptive_engine.py` for custom levels.

**Q: How many questions can I generate**
A: 1-20 questions per request via `num_questions` parameter.

**Q: Is my data private?**
A: Data logged for improvement. Configure `LOGS_ENABLED` in `.env`.

---

## 🎉 You're Ready!

Your Hybrid Education AI is now running. Start using it to:
- Ask educational questions
- Analyze student code
- Generate assessments
- Check academic integrity
- Support learning goals

**Happy Learning! 🚀**

---

*Quick Start Guide - Version 1.0*
*Last Updated: February 21, 2026*
