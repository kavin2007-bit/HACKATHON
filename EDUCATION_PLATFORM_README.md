# 🎓 AI Education & Skilling Platform

**Personalized learning with explainable AI, multilingual support, and adaptive guidance**

## Vision

Transform education through:
- **Personalized Learning**: Adaptive guidance that matches each student's pace and learning style
- **Clear Feedback**: Rubric-aware evaluation with actionable insights
- **Confidence Building**: Explainable AI that reduces anxiety and increases mastery
- **Inclusive Access**: Multilingual support (10+ languages) with voice interfaces
- **Academic Integrity**: Built-in originality checks and citation helpers

---

## 🚀 Features

### 1. 🧠 **Concept Coach**
- Stepwise, personalized guidance on any topic
- Practice questions with increasing difficulty
- Common mistakes and solutions
- Mastery tracking across topics
- **Supports**: All Indian languages + English

### 2. ✍️ **Rubric-Based Feedback**
- Detailed evaluation on:
  - **Essays**: Structure, arguments, clarity, evidence
  - **Code**: Functionality, style, efficiency, best practices
  - **Presentations**: Content, delivery, engagement, design
  - **Labs**: Methodology, accuracy, analysis, conclusions
- **Scoring**: Criterion-by-criterion breakdown
- **Actionable**: Specific improvement recommendations

### 3. 📅 **Study Planner**
- Spaced repetition using Leitner system
- Optimal spacing: 1, 3, 7, 14, 30 days
- Exam readiness assessment
- Weak area identification
- Personalized revision schedule

### 4. ✅ **Academic Integrity**
- Originality scoring (0-100%)
- Citation helper and suggestions
- Paraphrasing recommendations
- Anti-cheat pattern detection
- Anti-plagiarism built-in

### 5. 🎬 **AI Video Scripts**
- Generate scripts for educational videos
- Detailed scene descriptions
- Visual animation suggestions
- Perfect for HeyGen, Synthesia, D-ID
- **Support**: Any language

### 6. 📊 **Mastery Tracking**
- Real-time learning analytics
- Progress visualization
- Mastery levels: Beginner → Advanced → Expert
- Personalized recommendations
- Learning insights and patterns

### 7. 🌍 **Multilingual Support**
- **10+ Languages Supported**:
  - Hindi, Tamil, Telugu, Kannada
  - Malayalam, Bengali, Gujarati
  - Marathi, Punjabi, English
- Content adaptation for cultural relevance
- Maintains educational accuracy

### 8. 💬 **AI Chat**
- ChatGPT-like interface
- Web search for accurate answers
- Works for any subject
- Instant responses

---

## 📥 Installation

### Prerequisites
- Python 3.9+
- OpenAI API key (get from https://platform.openai.com/api-keys)

### Setup

```bash
# 1. Navigate to project
cd d:\AMD\adaptive-edu-ai

# 2. Install dependencies
pip install fastapi uvicorn openai anthropic google-generativeai together
pip install numpy pandas scikit-learn requests beautifulsoup4

# 3. Set OpenAI API Key
# Edit .env\.env file:
# OPENAI_API_KEY=sk_YOUR_ACTUAL_KEY_HERE

# 4. Start server
C:\Python39\python.exe backend/main.py
```

---

## 🌐 Using the Platform

### Open in Browser
Once server shows "Application startup complete", go to:
```
http://localhost:8000/
```

### Choose Your Feature
Click on any feature card to use it:
1. **Concept Coach** - Learn any topic with stepwise guidance
2. **Rubric Feedback** - Get feedback on your work
3. **Study Planner** - Create study schedule
4. **Integrity Check** - Check originality of text
5. **Video Scripts** - Generate video explanations
6. **Mastery Tracking** - Track your progress
7. **Multilingual** - Translate content
8. **AI Chat** - Ask any question

---

## 📡 API Endpoints

### Health & Info
```
GET /health
GET /education/supported-languages
GET /education/features
```

### Concept Coaching
```
POST /education/concept-coach
{
    "topic": "Photosynthesis",
    "student_level": "intermediate",
    "language": "en"
}
```

### Rubric Feedback
```
POST /education/rubric-feedback
{
    "submission": "essay text here...",
    "submission_type": "essay",
    "rubric": {"Clarity": "10", "Structure": "10"},
    "language": "en"
}
```

### Study Planning
```
POST /education/study-plan
{
    "topics": ["Math", "Physics", "Chemistry"],
    "exam_date": "2024-03-15",
    "student_level": "intermediate",
    "language": "en"
}
```

### Academic Integrity
```
POST /education/integrity-check
{
    "text": "essay or assignment text...",
    "check_type": "plagiarism"
}
```

### Video Script Generation
```
POST /education/video-script
{
    "topic": "How Photosynthesis Works",
    "duration_minutes": 5,
    "language": "en"
}
```

### Mastery Tracking
```
POST /education/mastery-tracking
{
    "student_id": "student123",
    "topic": "Algebra",
    "answers": ["a", "b", "c"],
    "correct_answers": ["a", "a", "b"]
}
```

### Multilingual Content
```
POST /education/multilingual
{
    "content": "English content here...",
    "target_languages": ["hi", "ta", "te"]
}
```

### AI Chat
```
POST /chat/ask
{
    "question": "What is machine learning?",
    "use_search": true
}
```

---

## 🎯 Target Outcomes

✅ **Improved Learning**: Adaptive content matches student pace  
✅ **Increased Confidence**: Step-by-step guidance reduces anxiety  
✅ **Better Mastery**: Spaced repetition proven by research  
✅ **Inclusive Access**: Multilingual with voice support  
✅ **Academic Integrity**: Built-in originality checks  
✅ **Measurable Progress**: Real-time analytics and tracking  
✅ **Explainable AI**: Clear reasoning from AI assistance  
✅ **Video Education**: AI-generated educational content  

---

## 🔐 Security Features

- ✅ Plagiarism/Originality detection
- ✅ Citation helpers for proper attribution
- ✅ Anti-cheat pattern detection
- ✅ Paraphrasing guidance
- ✅ Academic integrity scoring

---

## 💡 Use Cases

### Students
- Learn concepts with personalized coaching
- Get feedback on essays and code
- Plan exam prep with spaced repetition
- Track learning progress
- Access multilingual content

### Teachers
- Generate video scripts easily
- Create rubric-based evaluation systems
- Monitor student progress
- Generate study materials
- Check academic integrity

### Institutions
- Provide inclusive education (10+ languages)
- Reduce student anxiety through explainable AI
- Improve learning outcomes with spaced repetition
- Ensure academic integrity
- Generate educational content at scale

---

## 🌟 Why This Platform?

### Problem Statement
Students learn differently, but education is often one-size-fits-all.
This causes:
- Anxiety and discouragement
- Poor retention despite studying
- Limited access for non-English speakers
- Difficulty tracking progress objectively

### Our Solution
**AI-Powered Personalization** that:
1. **Adapts** to each student's pace and style
2. **Explains** the reasoning behind feedback
3. **Tracks** mastery scientifically
4. **Includes** all students (10+ languages)
5. **Empowers** with clear guidance

---

## 🔧 Troubleshooting

### "Server not running"
```powershell
cd d:\AMD\adaptive-edu-ai
C:\Python39\python.exe backend/main.py
```

### "OPENAI_API_KEY not set"
1. Get key from https://platform.openai.com/api-keys
2. Edit `.env\.env` file
3. Add: `OPENAI_API_KEY=sk_YOUR_KEY`
4. Restart server

### "Port 8000 already in use"
```powershell
Get-Process python | Stop-Process -Force
# Wait 3 seconds, then start server again
```

---

## 📚 Learning Resources

### Spaced Repetition
- Based on Leitner system and forgetting curve
- Research shows 2-3x better retention
- Optimal intervals: 1, 3, 7, 14, 30 days

### Bloom's Taxonomy
- Our questions progress through:
  - Remember → Understand → Apply → Analyze → Evaluate → Create

### Rubric-Based Feedback
- Criterion-referenced evaluation
- Clear, actionable feedback
- Research shows it improves outcomes

---

## 🚀 Next Steps

1. **Setup**: Run the server (instructions above)
2. **Get API Key**: From OpenAI ($5-18 free credits)
3. **Visit**: http://localhost:8000/
4. **Start Learning**: Choose any feature
5. **Track Progress**: Monitor mastery levels

---

## 📞 Support

- Check the error messages - they're helpful!
- API documentation at `/docs`
- Features list at `/education/features`
- Supported languages at `/education/supported-languages`

---

**Transform education. One student at a time. 🎓**

*AI in Education & Skilling - Making quality learning accessible to everyone*
