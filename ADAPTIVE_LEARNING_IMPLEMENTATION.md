# Adaptive Learning Speed - Quick Implementation Guide

## 🚀 Quick Start (5 Minutes)

### 1. Basic Usage - Analyze Learning Speed

```python
import requests

BASE_URL = "http://localhost:8000"

# Analyze a user's learning speed
response = requests.post(
    f"{BASE_URL}/analyze-learning-speed",
    json={
        "question": "How do I understand machine learning?",
        "response_time_seconds": 10.5
    }
)

result = response.json()
print(f"Learning Speed: {result['user_profile']['learning_speed']}")
print(f"Vocabulary Level: {result['user_profile']['vocabulary_level']}")
print(f"Recommendations: {result['teaching_recommendations']}")
```

### 2. Get Adaptive Explanation

```python
# Get explanation adapted to their pace
response = requests.post(
    f"{BASE_URL}/adaptive-explanation",
    json={
        "question": "What is recursion?",
        "topic": "recursion",
        "learning_speed": "slow",  # Auto-detected
        "vocabulary_level": "beginner"
    }
)

adapted_content = response.json()
print(adapted_content['adapted_content']['adapted_explanation'])
```

### 3. Create Personalized Learning Path

```python
# Generate learning path based on pace
response = requests.post(
    f"{BASE_URL}/adaptive-learning-path",
    json={
        "subject": "programming",
        "learning_speed": "slow",
        "vocabulary_level": "beginner",
        "duration_weeks": 12
    }
)

path = response.json()
print(f"Total Duration: {path['total_duration']}")
for week in path['learning_path'][:3]:
    print(f"Week {week['week']}: {week['daily_time_commitment']} per day")
```

### 4. Get Real-Time Adjustments

```python
# Get recommendations based on performance
response = requests.post(
    f"{BASE_URL}/adaptive-adjustments",
    json={
        "learning_speed": "slow",
        "confusion_detected": True,
        "recent_performance": 65.0
    }
)

adjustments = response.json()
if adjustments['recommended_adjustments']['should_slow_down']:
    print("⚠️ Slowing down content...")
if adjustments['recommended_adjustments']['should_add_examples']:
    print("📚 Adding more examples...")
```

---

## 🎯 Integration Examples

### Example 1: ChatBot with Adaptive Learning

```python
class AdaptiveEducationChatbot:
    def __init__(self):
        self.base_url = "http://localhost:8000"
        self.user_profile = None
        self.questions_count = 0
    
    def process_question(self, question):
        # Step 1: Analyze learning speed
        analysis = requests.post(
            f"{self.base_url}/analyze-learning-speed",
            json={
                "question": question,
                "response_time_seconds": 10  # Can be detected from UI
            }
        ).json()
        
        # Step 2: Update user profile
        self.user_profile = analysis['user_profile']
        self.questions_count += 1
        
        # Step 3: Get adapted explanation
        adapted = requests.post(
            f"{self.base_url}/adaptive-explanation",
            json={
                "question": question,
                "topic": question.split()[0:3],
                "learning_speed": self.user_profile['learning_speed'],
                "vocabulary_level": self.user_profile['vocabulary_level']
            }
        ).json()
        
        return adapted['adapted_content']['adapted_explanation']
    
    def get_learning_path(self, subject):
        path = requests.post(
            f"{self.base_url}/adaptive-learning-path",
            json={
                "subject": subject,
                "learning_speed": self.user_profile['learning_speed'],
                "vocabulary_level": self.user_profile['vocabulary_level'],
                "duration_weeks": 8
            }
        ).json()
        return path
```

### Example 2: Web Application

```javascript
// JavaScript/React Integration

async function getAdaptiveExplanation(question) {
    // Detect response time from when question was typed
    const responseTime = calculateResponseTime();
    
    // Analyze learning speed
    const analysis = await fetch('/api/analyze-learning-speed', {
        method: 'POST',
        body: JSON.stringify({
            question: question,
            response_time_seconds: responseTime
        })
    }).then(r => r.json());
    
    // Show adaptation indicator
    showLearningSpeedIndicator(analysis.user_profile.learning_speed);
    
    // Get adapted explanation
    const adapted = await fetch('/api/adaptive-explanation', {
        method: 'POST',
        body: JSON.stringify({
            question: question,
            learning_speed: analysis.user_profile.learning_speed,
            vocabulary_level: analysis.user_profile.vocabulary_level
        })
    }).then(r => r.json());
    
    return adapted.adapted_content.adapted_explanation;
}

// Visual feedback for learning speed
function showLearningSpeedIndicator(speed) {
    const indicator = document.getElementById('learning-speed');
    indicator.innerHTML = `
        <span class="badge ${speed === 'slow' ? 'slow' : 
                            speed === 'fast' ? 'fast' : 'medium'}">
            Learning Speed: ${speed.toUpperCase()}
        </span>
    `;
}
```

---

## 📊 Key Metrics Explained

### Understanding the Analysis Output

```json
{
  "speech_rate_wpm": 95,          // Words per minute (95 = average)
  "vocabulary_level": "beginner",  // Simple words vs technical terms
  "question_type": "clarification", // Type of question asked
  "question_depth": "shallow",     // How deep is the inquiry
  "shows_confusion": false,        // Confusion indicators detected?
  "learning_speed": "medium"       // Detected learning pace
}
```

### Speech Rate Guidelines
```
< 80 WPM  →  SLOW learner (takes time to think)
80-130 WPM → MEDIUM learner (normal pace)
> 130 WPM  → FAST learner (quick thinker)
```

### Vocabulary Levels
```
BEGINNER:      Uses simple words (< 15% complex)
INTERMEDIATE:  Mix of simple and technical (15-30% complex)
ADVANCED:      Uses technical terms (> 30% complex)
```

---

## 🔧 Customization

### Adjust Sensitivity

```python
# Modify speaking analyzer thresholds
from backend.ai.speaking_analyzer import SpeakingPatternAnalyzer

analyzer = SpeakingPatternAnalyzer()

# Change WPM thresholds
analyzer._determine_pace = lambda wpm: (
    "fast" if wpm > 150 else  # More strict
    "medium" if wpm > 100 else
    "slow"
)
```

### Custom Adaptation Rules

```python
# Override default adaptation profile
from backend.ai.adaptive_speed import AdaptiveSpeedEngine

engine = AdaptiveSpeedEngine()

# Custom profile for your needs
engine.learning_profiles["custom"] = {
    "explanation_length": "extended",
    "example_count": 5,
    "step_breakdown": "ultra_detailed",
    "vocabulary": "very_simple",
    "pacing": "very_slow",
    "visual_aids": True,
    "real_world_examples": 5
}
```

---

## 🎓 Teaching Strategy Recommendations

### For Slow Learners
```
Content Delivery:
┌─────────────────────────────────────┐
│ 1. Simple Definition (10%)           │
│ 2. Real-world Analogy (20%)          │
│ 3. 4-5 Code Examples (40%)           │
│ 4. Step-by-Step Guide (20%)          │
│ 5. Practice Problems (10%)           │
└─────────────────────────────────────┘
Total Time: 45-60 minutes per concept
```

### For Medium Learners
```
Content Delivery:
┌─────────────────────────────────────┐
│ 1. Definition + Context (20%)        │
│ 2. 2 Examples (30%)                  │
│ 3. Key Concepts (30%)                │
│ 4. Application (20%)                 │
└─────────────────────────────────────┘
Total Time: 20-30 minutes per concept
```

### For Fast Learners
```
Content Delivery:
┌─────────────────────────────────────┐
│ 1. Formal Definition (50%)           │
│ 2. Advanced Example (30%)            │
│ 3. Challenge Problems (20%)          │
└─────────────────────────────────────┘
Total Time: 5-10 minutes per concept
```

---

## 📈 Monitoring Progress

### Track Learning Patterns

```python
def analyze_learning_progress(user_id, num_questions=10):
    """Analyze user's learning pattern over multiple questions"""
    history = get_user_question_history(user_id)[-num_questions:]
    
    speeds = [q['learning_speed'] for q in history]
    performances = [q['performance'] for q in history]
    
    # Detect trends
    speed_trend = "improving" if speeds[-3:] == speeds[-6:-3] else "changing"
    performance_trend = "improving" if performances[-1] > performances[-5] else "declining"
    
    return {
        "dominant_speed": max(set(speeds), key=speeds.count),
        "speed_stability": len(set(speeds)) == 1,
        "performance_trend": performance_trend,
        "performance_average": sum(performances) / len(performances),
        "recommendation": generate_recommendation(speeds, performances)
    }
```

---

## 🔄 Continuous Improvement

The system learns and improves with each interaction:

1. **Initial Meeting** (Q1): Rough speed estimate
2. **After 3 Questions**: Profile solidifies  
3. **After 10 Questions**: High confidence profile
4. **Ongoing**: Auto-adjusts to changes in learning speed

---

## 🆘 Troubleshooting

### Issue: Speed detected incorrectly

**Solution:**
```bash
# Manually override for this session
curl -X POST "http://localhost:8000/adaptive-explanation" \
  -H "Content-Type: application/json" \
  -d '{
    "question": "...",
    "learning_speed": "fast",  # Manual override
    "vocabulary_level": "advanced"
  }'
```

### Issue: Explanations too long/short

**Solution:**
```python
# Adjust preferred length
analyzer.user_profile["preferred_explanation_length"] = "brief"  # or "detailed"
```

---

## 📚 Complete Flow Diagram

```
┌────────────────────────────────────────────────────────────────┐
│ USER ASKS QUESTION                                             │
│ "I'm confused about loops..."                                  │
└────────────────────┬───────────────────────────────────────────┘
                     │
        ┌────────────┼────────────┐
        │            │            │
        ▼            ▼            ▼
    TIMING      CONTENT        CONTEXT
    8.5 sec     "confused"     Simple words
        │            │            │
        └────────────┼────────────┘
                     │
                     ▼
            ┌──────────────────────┐
            │  LEARNING SPEED      │
            │  DETECTED: SLOW      │
            └──────┬───────────────┘
                   │
    ┌──────────────┼──────────────┐
    │              │              │
    ▼              ▼              ▼
  PROFILE      CONFIG         CONTENT
  Slow         Verbose        4+ Examples
  Beginner     Simple          Detailed steps
  Humble       More help       Real analogies
    │              │              │
    └──────────────┼──────────────┘
                   │
                   ▼
        ┌──────────────────────┐
        │  GENERATE EXPLANATION│
        │  - Very detailed     │
        │  - Simple language   │
        │  - 5 code examples   │
        │  - Step-by-step      │
        │  - Anti-patterns     │
        │  - Practice problems │
        └──────────────────────┘
                   │
                   ▼
        ┌──────────────────────┐
        │  USER GETS CUSTOM    │
        │  LEARNING EXPERIENCE │
        └──────────────────────┘
```

---

## 🎉 You're Ready!

Your adaptive learning system is now:
- ✅ Detecting individual learning speeds
- ✅ Personalizing explanations
- ✅ Adjusting pacing in real-time
- ✅ Tracking progress
- ✅ Continuously improving

**Every student learns differently. Now, every explanation is different too!** 🎓
