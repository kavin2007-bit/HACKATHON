# Hybrid Education AI - Complete Implementation

A production-ready, curriculum-aligned educational AI system combining Retrieval-Augmented Generation (RAG), intelligent query routing, code analysis, and academic integrity features for safe, reliable, and scalable learning support.

## 🎯 System Overview

### Core Architecture

The Hybrid Education AI system intelligently routes student queries through specialized handlers:

1. **Syllabus-Based Learning (RAG)**
   - Vector database with curriculum embeddings
   - Contextual retrieval from verified syllabus content
   - Curriculum-aligned responses free from hallucination

2. **General Knowledge Assistant**
   - LLM with safety filters
   - Confidence scoring system
   - Source citation capabilities

3. **Web Search Integration**
   - Real-time information for current events
   - SerpAPI integration
   - Source tracking and confidence metrics

4. **Coding Tutor**
   - Code quality analysis
   - Syntax error detection
   - Safe code execution with timeout protection
   - Interactive error explanations

5. **Learning Tools**
   - Adaptive quiz generation
   - Essay feedback with plagiarism detection
   - Citation generation (APA, MLA, Chicago, Harvard)
   - Mastery tracking

## 🚀 Features

### Intelligent Query Classification
- **Syllabus Questions**: Curriculum-specific topics
- **Coding Questions**: Programming challenges with language detection
- **Current Events**: Real-time web search queries
- **General Knowledge**: Broad educational questions
- **Essay Feedback**: Assessment and plagiarism detection
- **Quiz Generation**: Practice problems with adaptive difficulty
- **Study Planning**: Personalized learning strategies

### Safety & Integrity
- ✓ Content safety filters
- ✓ Plagiarism detection with similarity scoring
- ✓ Citation generation and verification
- ✓ Confidence scoring for all responses
- ✓ Human-in-the-loop review capability
- ✓ Encrypted data handling
- ✓ Role-based access control

### Code Analysis & Execution
- **Analysis**: Quality metrics, best practices, complexity, security
- **Execution**: Safe Python, Java, C++, JavaScript execution
- **Testing**: Automated test case validation
- **Error Explanation**: AI-powered error analysis and hints
- **Debugging Support**: Progressive hint system

### Adaptive Learning
- Adjusts response complexity by proficiency level
- Tracks mastery progress
- Provides guided hints instead of direct answers
- Step-by-step explanations and reflective prompts
- Practice recommendations based on performance

## 📋 Requirements

```
Python 3.9+
FastAPI
OpenAI API
SerpAPI (for web search)
Dependencies listed in requirements.txt
```

## ⚙️ Installation

### 1. Clone Repository
```bash
cd adaptive-edu-ai
```

### 2. Set Up Python Environment
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables
Create `.env` file:
```
OPENAI_API_KEY=your_openai_key
SERP_API_KEY=your_serpapi_key
MODEL_NAME=gpt-4o-mini
EMBEDDING_MODEL=text-embedding-3-small
DATABASE_URL=sqlite:///./test.db
VECTOR_DB_PATH=data/vector_index
CONFIDENCE_THRESHOLD=0.6
PLAGIARISM_THRESHOLD=0.8
ENABLE_WEB_SEARCH=true
ENABLE_PLAGIARISM_CHECK=true
ENABLE_CITATION=true
```

### 5. Initialize Vector Database
```bash
python -c "from ai.embeddings import create_embeddings_from_syllabus; create_embeddings_from_syllabus('data/syllabus')"
```

### 6. Run Server
```bash
uvicorn main:app --reload --host localhost --port 8000  # default local address; 0.0.0.0 for all interfaces
```

## 🔧 API Endpoints

### Learning Endpoints

#### POST `/ask`
**Query the AI**
```json
{
  "question": "What is recursion in Python?",
  "level": "intermediate",
  "session_id": "optional_session_id",
  "language": "python"
}
```

**Response**:
```json
{
  "answer": "...",
  "confidence": 0.85,
  "confidence_level": "High",
  "confidence_message": "...",
  "sources": [...],
  "type": "syllabus",
  "timestamp": "2026-02-21T10:30:00"
}
```

#### POST `/generate-quiz`
**Create practice questions**
```json
{
  "topic": "Python lists",
  "level": "intermediate",
  "num_questions": 5
}
```

### Coding Endpoints

#### POST `/analyze-code`
**Analyze code quality**
```json
{
  "code": "def hello():\n  print('Hello')",
  "language": "python",
  "submission_type": "analysis"
}
```

#### POST `/execute-code`
**Run code safely**
```json
{
  "code": "print('Hello World')",
  "language": "python",
  "submission_type": "execution"
}
```

#### POST `/explain-error`
**Get error explanation**
```
?error_message={error}&language=python&code={code_snippet}
```

### Assessment Endpoints

#### POST `/essay-feedback`
**Analyze essay**
```json
{
  "content": "Essay text...",
  "topic": "Climate Change",
  "check_plagiarism": true
}
```

#### POST `/check-plagiarism`
**Plagiarism detection**
```json
{
  "content": "Text to check",
  "references": ["reference1", "reference2"]
}
```

#### POST `/generate-citation`
**Format citation**
```json
{
  "source": {
    "author": "John Doe",
    "year": "2024",
    "title": "AI in Education",
    "publisher": "Academic Press"
  },
  "style": "APA"
}
```

## 📊 Project Structure

```
adaptive-edu-ai/
├── backend/
│   ├── ai/                    # AI Core
│   │   ├── adaptive_engine.py       # Response adaptation by level
│   │   ├── accuracy_checker.py      # Query classification
│   │   ├── confidence_score.py      # Confidence metrics
│   │   ├── embeddings.py            # Vector database
│   │   ├── general_ai.py            # General knowledge AI
│   │   ├── syllabus_rag.py          # RAG system
│   │   ├── web_search.py            # Search integration
│   │   └── prompt_templates.py      # Prompt engineering
│   │
│   ├── coding/               # Code Analysis
│   │   ├── code_analyzer.py        # Quality analysis
│   │   ├── code_executor.py        # Safe execution
│   │   ├── error_explainer.py      # Error analysis
│   │   └── test_case_runner.py     # Test automation
│   │
│   ├── learning/             # Learning Tools
│   │   ├── quiz_generator.py       # Quiz creation
│   │   ├── difficulty_adjuster.py  # Adaptive difficulty
│   │   ├── mastery_tracker.py      # Progress tracking
│   │   └── study_planner.py        # Study planning
│   │
│   ├── integrit/             # Academic Integrity
│   │   ├── plagiarism_check.py     # Similarity detection
│   │   ├── citation_generator.py   # Citation formatting
│   │   └── ai_usage_monitor.py     # Usage tracking
│   │
│   ├── api/                 # API Layer
│   │   ├── routes.py              # Route handlers
│   │   ├── user_routes.py         # User endpoints
│   │   └── auth.py                # Authentication
│   │
│   ├── database/            # Data Layer
│   │   ├── db.py                  # Database setup
│   │   ├── user_model.py          # User schema
│   │   ├── session_model.py       # Session tracking
│   │   ├── progress_model.py      # Learning progress
│   │   └── logs_model.py          # Activity logs
│   │
│   ├── utils/               # Utilities
│   │   ├── logger.py              # Logging
│   │   ├── validators.py          # Input validation
│   │   ├── encryption.py          # Data encryption
│   │   ├── chunking.py            # Text chunking
│   │   └── pdf_loader.py          # Document loading
│   │
│   ├── config.py                  # Configuration
│   ├── main.py                    # FastAPI app
│   └── router.py                  # Query routing
│
├── data/
│   ├── syllabus/               # Curriculum content
│   │   ├── school/
│   │   └── college/
│   ├── embeddings/             # Cached embeddings
│   ├── vector_index/           # Vector database
│   └── coding_content/         # Coding examples
│       ├── python/
│       ├── java/
│       └── cplusplus/
│
├── frontend/                   # React Frontend
│   ├── src/
│   │   ├── components/
│   │   ├── pages/
│   │   └── services/
│   └── package.json
│
├── tests/                      # Test Suite
├── docker-compose.yml          # Docker setup
├── requirements.txt            # Dependencies
└── README.md                   # This file
```

## 🧠 How It Works

### 1. Query Reception
- Student submits question via `/ask` endpoint
- Input validation and sanitization
- Session tracking initialization

### 2. Query Classification
- AI classifier determines query type
- Confidence-based routing decisions
- Language detection for code queries

### 3. Context Retrieval (if RAG)
- Vector database similarity search
- Top-K relevant syllabus documents
- Metadata extraction

### 4. Response Generation
- Type-specific prompt engineering
- Response adaptation to learning level
- Confidence scoring

### 5. Safety Checks
- Content filtering on input and output
- Plagiarism detection (if applicable)
- Citation verification

### 6. Response Formatting
- Structured JSON output
- Confidence indicators
- Source attribution
- Guidance for further learning

## 🎓 Learning Levels

### Beginner
- Simple terminology
- Basic examples
- Step-by-step breakdowns
- Encouragement-focused

### Intermediate
- Balanced depth and accessibility
- Real-world examples
- Best practices introduction
- Problem-solving approach

### Advanced
- Deep technical explanations
- Optimization details
- Research references
- Complex use cases

## 🔒 Security Features

- **Input Validation**: Pydantic models with constraints
- **Content Filtering**: Prohibited content detection
- **Plagiarism Detection**: Similarity matching algorithm
- **Data Encryption**: Secure communication channels
- **Rate Limiting**: API throttling
- **Authentication**: Token-based access control
- **Logging**: Complete audit trail

## 📈 Performance Metrics

| Metric | Target | Current |
|--------|--------|---------|
| Query Response Time | < 3s | Depends on API |
| Confidence Accuracy | > 85% | 0.6-0.95 |
| RAG Relevance | > 80% | Vector DB quality |
| Code Execute Timeout | 5s | Configurable |
| Plagiarism Detection | > 80% | 0.5-1.0 |

## 🚨 Error Handling

### Query Errors
- Safety violations → Explanatory message
- Empty questions → Validation error
- API timeout → Graceful fallback

### Code Errors
- Syntax errors → Error explanation with hints
- Runtime errors → Exception details
- Timeout → "Infinite loop detected" message
- Compilation errors → Compiler output

### System Errors
- Database errors → Logged, user-friendly message
- API errors → Retry logic with fallbacks
- Configuration errors → Clear setup instructions

## 🔄 Continuous Improvement

### Feedback Loop
1. Track response quality
2. Analyze student interactions
3. Identify weak areas
4. Update syllabi/prompts
5. Test improvements

### Metrics Tracked
- Query satisfaction scores
- Learning outcome improvements
- Error reduction rates
- System performance

## 📚 Integration Examples

### With LMS (Canvas, BlackBoard)
```python
# Via API or webhook
POST /ask
{
  "question": "...",
  "level": "intermediate",
  "lms_user_id": "..."
}
```

### With Code Judges
```python
POST /execute-code
{
  "code": "...",
  "language": "python",
  "test_cases": [...]
}
```

### With Learning Platforms
```python
POST /generate-quiz
{
  "topic": "...",
  "level": "...",
  "num_questions": 5
}
```

## 🐛 Troubleshooting

### Common Issues

**1. "OpenAI API key not found"**
```bash
# Check .env file exists and has correct format
export OPENAI_API_KEY=your_key
```

**2. "Vector database initialization failed"**
```bash
# Ensure syllabus files exist in data/syllabus/
python -c "from ai.embeddings import get_vector_store; vs = get_vector_store()"
```

**3. "Port already in use"**
```bash
# Change port in uvicorn command
uvicorn main:app --port 8001
```

**4. "Timeout on large documents"**
```python
# In config.py, increase timeout or chunk size
MAX_TOKENS = 3000
```

## 📖 Documentation

- **API Docs**: Visit `http://localhost:8000/docs` (Swagger UI)
- **ReDoc**: Visit `http://localhost:8000/redoc` (ReDoc)
- **Source Code**: Comprehensive docstrings on all functions
- **Examples**: See `examples/` directory

## 🤝 Contributing

1. Create feature branch: `git checkout -b feature/feature-name`
2. Commit changes: `git commit -am 'Add feature'`
3. Push to branch: `git push origin feature/feature-name`
4. Create Pull Request

## 📄 License

MIT License - See LICENSE file for details

## 🙏 Acknowledgments

- OpenAI for GPT models
- SerpAPI for web search
- Open-source Python community

## 📞 Support

For issues, questions, or suggestions:
- Create an issue on GitHub
- Email: support@edu-ai.com
- Documentation: docs.edu-ai.com

## 🔮 Future Enhancements

- [ ] Multi-language support (Spanish, French, Hindi, etc.)
- [ ] Voice input/output capabilities
- [ ] Advanced analytics dashboard
- [ ] Teacher-facing analytics portal
- [ ] Mobile app (iOS/Android)
- [ ] Offline mode support
- [ ] Blockchain-based credential verification
- [ ] Advanced peer learning features

---

**Version**: 1.0.0
**Last Updated**: February 21, 2026
**Status**: Production Ready ✓
