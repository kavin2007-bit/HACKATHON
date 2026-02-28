# API Reference - Hybrid Education AI

## Base URL
```
http://localhost:8000
```

## Authentication
Currently no authentication required. For production, implement JWT tokens.

---

## Health & Info Endpoints

### GET /health
Check API health status.

**Response:**
```json
{
  "status": "healthy",
  "timestamp": "2026-02-21T10:30:00.123Z",
  "version": "1.0.0"
}
```

**Status Codes:** 200 OK

---

### GET /
Get API information and available endpoints.

**Response:**
```json
{
  "name": "Hybrid Education AI",
  "version": "1.0.0",
  "description": "...",
  "endpoints": {...}
}
```

**Status Codes:** 200 OK

---

## Learning Endpoints

### POST /ask
Main endpoint for asking educational questions. Routes to appropriate AI system.

**Request:**
```json
{
  "question": "What is recursion?",
  "level": "beginner",
  "session_id": "optional_session_123",
  "language": "python"
}
```

**Parameters:**
| Name | Type | Required | Description |
|------|------|----------|-------------|
| question | string | ✓ | The question (1-5000 chars) |
| level | string | | beginner/intermediate/advanced |
| session_id | string | | Optional session tracking |
| language | string | | Programming language if code-related |

**Response:**
```json
{
  "answer": "Recursion is a programming technique...",
  "confidence": 0.85,
  "confidence_level": "High",
  "confidence_message": "This answer is based on reliable sources...",
  "sources": [
    {
      "title": "Python Glossary",
      "url": "https://...",
      "relevance": "95%"
    }
  ],
  "type": "syllabus",
  "learning_level": "beginner",
  "timestamp": "2026-02-21T10:30:00.123Z",
  "error": false
}
```

**Status Codes:**
- 200 OK - Successfully processed
- 400 Bad Request - Invalid input
- 500 Internal Server Error - System error

**Example:**
```bash
curl -X POST "http://localhost:8000/ask" \
  -H "Content-Type: application/json" \
  -d '{
    "question": "Explain list comprehensions",
    "level": "intermediate"
  }'
```

---

### POST /generate-quiz
Generate practice quiz questions for a topic.

**Request:**
```json
{
  "topic": "Python functions",
  "level": "intermediate",
  "num_questions": 5
}
```

**Parameters:**
| Name | Type | Required | Range | Description |
|------|------|----------|-------|-------------|
| topic | string | ✓ | | Topic to quiz on |
| level | string | | | beginner/intermediate/advanced |
| num_questions | integer | | 1-20 | Number of questions |

**Response:**
```json
{
  "topic": "Python functions",
  "level": "intermediate",
  "total_questions": 5,
  "questions": [
    {
      "type": "multiple-choice",
      "question": "What is a function?",
      "options": ["A", "B", "C", "D"],
      "correct_answer": "B",
      "explanation": "A function is..."
    },
    {
      "type": "short-answer",
      "question": "How do you define a function?",
      "correct_answer": "Using def keyword",
      "explanation": "..."
    }
  ],
  "timestamp": "2026-02-21T10:30:00.123Z"
}
```

**Status Codes:** 200, 400, 500

---

## Coding Endpoints

### POST /analyze-code
Analyze code quality, best practices, and potential issues.

**Request:**
```json
{
  "code": "def hello(name):\n  print(f'Hello {name}')",
  "language": "python",
  "submission_type": "analysis"
}
```

**Parameters:**
| Name | Type | Required | Description |
|------|------|----------|-------------|
| code | string | ✓ | Code to analyze |
| language | string | ✓ | python/java/cpp/javascript |
| submission_type | string | | analysis/execution/test |

**Response:**
```json
{
  "overall_score": 85,
  "syntax_issues": [],
  "code_quality": {
    "readability": {
      "score": 90,
      "issues": []
    },
    "complexity": {
      "score": 85,
      "level": "Low",
      "estimated_cyclomatic_complexity": 2
    },
    "documentation": {
      "score": 70,
      "level": "Fair"
    },
    "naming": {...},
    "structure": {...}
  },
  "best_practices": {
    "score": 80,
    "recommendations": [...]
  },
  "performance_issues": [],
  "security_issues": [],
  "feedback": [
    "✓ No syntax errors detected",
    "✓ Good code readability"
  ],
  "language": "python",
  "timestamp": "2026-02-21T10:30:00.123Z"
}
```

**Status Codes:** 200, 400, 500

---

### POST /execute-code
Execute code safely and return output.

**Request:**
```json
{
  "code": "print('Hello, World!')",
  "language": "python",
  "submission_type": "execution"
}
```

**Response (Success):**
```json
{
  "success": true,
  "output": "Hello, World!\n",
  "stderr": "",
  "return_code": 0,
  "timestamp": "2026-02-21T10:30:00.123Z"
}
```

**Response (Timeout):**
```json
{
  "success": false,
  "error": "Code execution timed out after 5 seconds",
  "output": "Partial output...",
  "timestamp": "2026-02-21T10:30:00.123Z"
}
```

**Supported Languages:**
- python
- java (requires javac, java)
- cpp (requires g++)
- javascript (requires node)

**Status Codes:** 200, 400, 500

---

### POST /execute-code (with test cases)
Run code against test cases.

**Request:**
```json
{
  "code": "def add(a, b):\n  return a + b",
  "language": "python",
  "submission_type": "test",
  "test_cases": [
    {
      "input": "add(2, 3)",
      "expected_output": "5"
    },
    {
      "input": "add(-1, 1)",
      "expected_output": "0"
    }
  ]
}
```

**Response:**
```json
{
  "total_tests": 2,
  "passed": 2,
  "failed": 0,
  "success_rate": 100.0,
  "test_results": [
    {
      "test_number": 1,
      "input": "add(2, 3)",
      "expected": "5",
      "actual": "5",
      "passed": true,
      "error": ""
    }
  ],
  "timestamp": "2026-02-21T10:30:00.123Z"
}
```

**Status Codes:** 200, 400, 500

---

### POST /explain-error
Get AI explanation for a programming error.

**Request:**
```json
{
  "error_message": "NameError: name 'x' is not defined",
  "language": "python",
  "code": "print(x)"
}
```

**Alternative (Query Parameters):**
```
POST /explain-error?error_message=NameError&language=python&code=print(x)
```

**Response:**
```json
{
  "error": "NameError: name 'x' is not defined",
  "language": "python",
  "explanation": "This error means... Here's how to fix it...",
  "error_type": "NameError",
  "severity": "error",
  "suggestions": [
    "Define the variable before using it",
    "Check for typos in variable name"
  ],
  "timestamp": "2026-02-21T10:30:00.123Z"
}
```

**Error Types Recognized:**
- SyntaxError
- TypeError
- NameError
- IndexError
- KeyError
- ValueError
- ZeroDivisionError
- AttributeError
- ImportError
- RuntimeError

**Status Codes:** 200, 400, 500

---

## Assessment Endpoints

### POST /essay-feedback
Analyze essay and provide feedback.

**Request:**
```json
{
  "content": "Climate change is a major global issue...",
  "topic": "Climate Change",
  "check_plagiarism": true
}
```

**Parameters:**
| Name | Type | Required | Description |
|------|------|----------|-------------|
| content | string | ✓ | Essay text (min 10 chars) |
| topic | string | | Essay topic |
| check_plagiarism | boolean | | Check for plagiarism |

**Response:**
```json
{
  "topic": "Climate Change",
  "feedback": "Your essay presents an interesting argument...",
  "plagiarism_check": {
    "is_plagiarized": false,
    "plagiarism_score": 0.15,
    "threshold": 0.8,
    "flagged_segments": [],
    "recommendation": "Low plagiarism risk. Likely original work."
  },
  "timestamp": "2026-02-21T10:30:00.123Z"
}
```

**Status Codes:** 200, 400, 500

---

## Integrity Endpoints

### POST /check-plagiarism
Check content for plagiarism.

**Request:**
```json
{
  "content": "The content to check for plagiarism...",
  "references": [
    "Reference text 1...",
    "Reference text 2..."
  ]
}
```

**Parameters:**
| Name | Type | Required | Description |
|------|------|----------|-------------|
| content | string | ✓ | Content to check |
| references | array | | Reference texts |

**Response:**
```json
{
  "is_plagiarized": false,
  "plagiarism_score": 0.25,
  "threshold": 0.8,
  "similarities": [
    {
      "reference_id": 0,
      "similarity": 0.25,
      "matches": [...]
    }
  ],
  "flagged_segments": [],
  "recommendation": "Low plagiarism risk. Likely original work.",
  "timestamp": "2026-02-21T10:30:00.123Z"
}
```

**Plagiarism Levels:**
- < 0.5: Low risk (clear)
- 0.5-0.7: Moderate (review)
- 0.7-0.9: High (likely plagiarized)
- > 0.9: Very High (flagged)

**Status Codes:** 200, 400, 500

---

### POST /generate-citation
Generate properly formatted citation.

**Request:**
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

**Parameters:**
| Name | Type | Required | Options |
|------|------|----------|---------|
| source | object | ✓ | See below |
| style | string | | APA, MLA, Chicago, Harvard |

**Source Object Fields:**
```json
{
  "author": "Author Name",
  "year": "2024",
  "title": "Work Title",
  "publisher": "Publisher Name",  // For books
  "url": "https://...",            // For web sources
  "website_name": "Website",       // For web sources
  "access_date": "2024-02-21"     // Optional
}
```

**Response:**
```json
{
  "citation": "Doe, J. (2024). AI in Education. Academic Press.",
  "style": "APA",
  "timestamp": "2026-02-21T10:30:00.123Z"
}
```

**Supported Styles:**
- **APA**: (Author Year). Title. Publisher.
- **MLA**: Author. "Title." Website, Year, URL.
- **Chicago**: Author. "Title." Website. Year. URL.
- **Harvard**: Author, Year. Title. Publisher.

**Status Codes:** 200, 400, 500

---

## Error Response Format

All error responses follow this format:

```json
{
  "error": true,
  "message": "Description of what went wrong",
  "type": "ErrorType",
  "timestamp": "2026-02-21T10:30:00.123Z",
  "error_message": "Detailed error message"
}
```

**Common Error Types:**
- ValidationError - Input validation failed
- RuntimeError - Server error during processing  
- TimeoutError - Request took too long
- NotFoundError - Resource not found
- AuthenticationError - Auth required/failed
- InternalServerError - Unexpected error

---

## Status Codes

| Code | Meaning | Common Causes |
|------|---------|---------------|
| 200 | OK | Request successful |
| 400 | Bad Request | Invalid input, missing required fields |
| 401 | Unauthorized | Authentication required (future) |
| 404 | Not Found | Endpoint doesn't exist |
| 422 | Unprocessable Entity | Validation error in request |
| 500 | Internal Server Error | Server-side error |
| 503 | Service Unavailable | API down or overloaded |

---

## Rate Limiting

Currently unlimited. For production, implement:
- 60 requests/minute per user
- 1000 requests/hour per API key
- Burst limit: 10 requests/second

---

## Data Types & Validation

### String Fields
- Max length enforced
- Special characters allowed
- UTF-8 encoding

### Enum Fields
- Must be one of allowed values
- Case-sensitive

### Integer Fields
- Range validation applied
- Non-negative when specified

### Arrays
- Max items enforced
- Duplicate handling varies by field

---

## Examples

### Example 1: Ask a Question
```bash
curl -X POST "http://localhost:8000/ask" \
  -H "Content-Type: application/json" \
  -d '{
    "question": "How do I use decorators in Python?",
    "level": "intermediate"
  }' | jq
```

### Example 2: Analyze Code
```bash
curl -X POST "http://localhost:8000/analyze-code" \
  -H "Content-Type: application/json" \
  -d '{
    "code": "for i in range(10):\n  print(i)",
    "language": "python"
  }' | jq .overall_score
```

### Example 3: Generate Quiz
```bash
curl -X POST "http://localhost:8000/generate-quiz" \
  -H "Content-Type: application/json" \
  -d '{
    "topic": "Python dictionaries",
    "level": "beginner",
    "num_questions": 3
  }' | jq .questions
```

### Example 4: Python Request
```python
import requests
import json

response = requests.post(
    "http://localhost:8000/ask",
    json={
        "question": "What is OOP?",
        "level": "advanced"
    }
)

data = response.json()
print(f"Confidence: {data['confidence']}")
print(f"Answer: {data['answer'][:100]}...")
```

---

## Rate Limiting Best Practices

1. **Batch requests** when possible
2. **Cache responses** for repeated queries
3. **Implement exponential backoff** for retries
4. **Monitor usage** to stay within limits

---

## Versioning

Current version: **1.0.0**

Future versions will maintain backward compatibility. Breaking changes will increment major version.

API URL structure for future versions:
```
/v2/ask
/v2/analyze-code
```

---

## WebSocket Support (Future)

Real-time streaming responses coming soon:
```
ws://localhost:8000/stream/ask
```

---

## GraphQL API (Future)

Alternative GraphQL endpoint planned:
```
POST /graphql
```

---

## Further Documentation

- Interactive Docs: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc
- README: See README_COMPLETE.md
- Quick Start: See QUICKSTART.md

---

*API Reference - Version 1.0*
*Last Updated: February 21, 2026*
