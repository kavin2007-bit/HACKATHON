# 🤖 AI Model Selection Quick Guide

## The Simplest Possible Explanation

Your AI chat can now use different "brain models" from different companies.

### Three Questions to Pick Your Model:

**Q1: Do you care about COST?**
- Yes, keep it cheap → Use `gpt-4o-mini` 💰
- No, I want quality → Use `gpt-4o` or `gpt-4` ⭐

**Q2: Do you need SPEED?**
- Yes, fast responses → Use `gpt-4o-mini` or `gpt-3.5-turbo` ⚡
- No, quality matters → Use `gpt-4` or `claude-3-opus` 🧠

**Q3: What TYPE of learning?**
- General subjects → Use `gpt-4o` ⭐
- Math/Logic/Reasoning → Use `claude-3-opus` 🧠
- Coding → Use `gpt-4` 💻
- Budget education → Use `gpt-4o-mini` 💰

---

## Visual Decision Guide

```
START HERE
    ↓
How many students?
├─ 1-10 students    → Quality matters → Use gpt-4
├─ 10-100 students  → Balance        → Use gpt-4o ⭐
├─ 100+ students    → Cost matters   → Use gpt-4o-mini
└─ Unlimited        → Budget         → Use gpt-3.5-turbo

Subject type?
├─ Math/Science  → Reasoning → Use claude-3-opus
├─ Coding        → Logic     → Use gpt-4
├─ General       → Balanced  → Use gpt-4o ⭐
└─ Language Arts → Nuance    → Use claude-3-sonnet
```

---

## Instant Models Reference

| Need | Use This | Speed | Cost |
|------|----------|-------|------|
| **Best Overall** ⭐ | `gpt-4o` | 🟢 Fast | 🟡 Medium |
| Budget | `gpt-4o-mini` | 🟢 Very Fast | 🟢 Cheap |
| Top Quality | `gpt-4` | 🔴 Slow | 🔴 Expensive |
| Reasoning | `claude-3-opus` | 🔴 Slow | 🔴 Expensive |
| Cheap | `gpt-3.5-turbo` | 🟢 Very Fast | 🟢 Very Cheap |

---

## How to Change Model (3 Steps)

### Step 1: Open `.env` File
```
Find the line: PRIMARY_MODEL=gpt-4o-mini
```

### Step 2: Change to Model You Want
```
Pick from:
- gpt-4o            ⭐ RECOMMENDED
- gpt-4             (for best quality)
- gpt-4o-mini       (for speed/cost)
- gpt-3.5-turbo     (for cheapest)
- claude-3-opus-20240229       (for reasoning)
- claude-3-sonnet-20240229     (balanced)
- gemini-pro        (Google)
```

### Step 3: Restart Server
```bash
python -m backend.main
```

---

## Models by Provider

```
🔵 OpenAI (5 models)
   ├─ gpt-4          (Most advanced)
   ├─ gpt-4o         (Best for education) ⭐
   ├─ gpt-4o-mini    (Fast & cheap)
   ├─ gpt-3.5-turbo  (Cheapest)
   └─ gpt-4-turbo    (Long documents)

🟠 Anthropic/Claude (3 models)
   ├─ claude-3-opus-20240229       (Best reasoning)
   ├─ claude-3-sonnet-20240229     (Balanced)
   └─ claude-3-haiku-20240307      (Fast)

🟡 Google (1 model)
   └─ gemini-pro     (Multimodal)

🟣 Meta (1 model)
   └─ llama-2-70b    (Open-source)
```

---

## Cost Per 1000 Questions (Approximate)

```
Very Cheap:  gpt-3.5-turbo      = $0.10-0.20
Cheap:       gpt-4o-mini        = $0.30-0.50  ⭐ BEST VALUE
Medium:      gpt-4o             = $2.00-3.00  ⭐
Expensive:   gpt-4              = $5.00-8.00
Very Exp:    claude-3-opus      = $5.00-8.00
```

---

## Speed Ranking (Slowest to Fastest)

```
Slowest    gpt-4                    (10+ seconds)
           claude-3-opus            (8-10 seconds)
           gpt-4o                   (3-5 seconds) ⭐
           claude-3-sonnet          (3-5 seconds)
           gpt-4o-mini              (2-3 seconds)
Fastest    gpt-3.5-turbo            (1-2 seconds)
```

---

## Quality Ranking (Worst to Best)

```
Worst      gpt-3.5-turbo            (Good for simple)
           gpt-4o-mini              (Good for most)
           gpt-4o                   (Very good) ⭐
           claude-3-sonnet          (Very good)
Best       gpt-4                    (Excellent)
           claude-3-opus            (Excellent)
```

---

## For Education: My Recommendation

### If You Have 1 API Key
```
👉 Get OpenAI key
👉 Use gpt-4o
👉 Perfect balance of cost, speed, quality
```

### If You Think About Math/Logic
```
👉 Get Anthropic key
👉 Use claude-3-opus-20240229
👉 Best for reasoning subjects
```

### If Cost is Everything
```
👉 Get OpenAI key
👉 Use gpt-4o-mini
👉 Still good quality, very cheap
```

### If You Want Best Everything
```
👉 Get both OpenAI AND Anthropic keys
👉 Use gpt-4o for general
👉 Use claude-3-opus for complex problems
```

---

## Real Cost Examples

### Teaching 100 Students for a Month

**Using gpt-4o-mini (Cheap)**
```
100 students × 4 questions/day × 30 days = 12,000 questions
12,000 × $0.0005 per question = $6/month
per student ≈ $0.06
```

**Using gpt-4o (Recommended)**
```
100 students × 4 questions/day × 30 days = 12,000 questions
12,000 × $0.002 per question = $24/month
per student ≈ $0.24
```

**Using gpt-4 (Premium)**
```
100 students × 4 questions/day × 30 days = 12,000 questions
12,000 × $0.01 per question = $120/month
per student ≈ $1.20
```

---

## Setup Required (First Time Only)

### 1. Pick Your Provider(s)
```
OpenAI  → https://platform.openai.com/api-keys
Claude  → https://console.anthropic.com/
Google Gemini → https://makersuite.google.com/app/apikey
```

### 2. Get API Key
```
Click "Create API Key"
Copy the key (looks like: sk_...)
```

### 3. Add to .env
```bash
OPENAI_API_KEY=sk_your_key_here
ANTHROPIC_API_KEY=sk_ant_your_key_here
```

### 4. Install Libraries (if needed)
```bash
pip install anthropic          # For Claude
pip install google-generativeai # For Gemini
```

### 5. Pick Your Model
```bash
Edit .env:
PRIMARY_MODEL=gpt-4o
```

### 6. Restart Server
```bash
python -m backend.main
```

**Done!** 🎉

---

## Troubleshooting

**Q: I don't see my responses**
```
→ Make sure API key in .env is correct
→ Check you're using a valid model name
→ Check internet connection
```

**Q: Responses are too slow**
```
→ Use: gpt-4o-mini or gpt-3.5-turbo
→ Avoid: gpt-4 or claude-3-opus
```

**Q: It's too expensive**
```
→ Use: gpt-4o-mini (cheap)
→ Avoid: gpt-4 or claude-3-opus (expensive)
```

**Q: Quality not good enough**
```
→ Use: gpt-4 or claude-3-opus
→ Avoid: gpt-3.5-turbo or gpt-4o-mini
```

---

## File You Need

```
📄 .env               ← Edit this (change PRIMARY_MODEL line)
📖 .env.example       ← Reference for all options
📚 PROFESSIONAL_AI_MODELS_ADDED.md
📚 HOW_TO_USE_PROFESSIONAL_AI_MODELS.md
📚 MODEL_SWITCHER_CHEATSHEET.md
```

---

## One Sentence Per Model

```
GPT-4o          → "The Swiss Army knife - good at everything" ⭐
GPT-4           → "The expert - best at complex problems"
GPT-4o-mini     → "The speed demon - fast and cheap"
GPT-3.5-turbo   → "The budget option - very cheap"
Claude 3 Opus   → "The logician - best at reasoning"
Claude 3 Sonnet → "The balanced Claude - fast Claude"
Gemini Pro      → "The multimodal - handles images"
```

---

## Money-Saving Tips

```
💡 Use gpt-4o-mini for 80% of questions
   → It's cheap and good

💡 Use gpt-4 for 20% of complex questions
   → When you need the best

💡 Use gpt-3.5-turbo for very simple Q&A
   → Fastest, cheapest option

💡 Check costs before picking
   → Small difference in quality can big difference in cost

💡 Rotate models if running large scale
   → Spread load across providers
```

---

## My Top 3 Recommendations

### 🥇 BEST OVERALL (Education)
```
gpt-4o
✓ Great quality
✓ Fast responses
✓ Reasonable cost
✓ 128K context
→ USE THIS
```

### 🥈 BEST VALUE (If Budget-Conscious)
```
gpt-4o-mini
✓ Very fast
✓ Very cheap
✓ Still good quality
✓ Large context
→ SECOND CHOICE
```

### 🥉 BEST FOR REASONING (Math/Logic)
```
claude-3-opus-20240229
✓ Best reasoning
✓ Excellent explanations
✓ Good for complex
✓ 200K context
→ FOR SPECIFIC SUBJECTS
```

---

## Next Action

Edit `.env`:
```bash
# Change this line:
PRIMARY_MODEL=gpt-4o-mini

# To this:
PRIMARY_MODEL=gpt-4o

# Save and run:
python -m backend.main
```

**That's it!** Your AI now uses GPT-4o (recommended). 🚀

---

For more details: Read `PROFESSIONAL_AI_MODELS_ADDED.md`
