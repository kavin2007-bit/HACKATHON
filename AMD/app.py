from flask import Flask, request, jsonify, render_template
import requests
import json
import sys
from pathlib import Path

app = Flask(__name__)

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "gemma:2b"

# Setup path for translator import
BASE_DIR = Path(__file__).resolve().parent
ADAPTIVE_DIR = BASE_DIR.parent / "adaptive-edu-ai"
if str(ADAPTIVE_DIR) not in sys.path:
    sys.path.insert(0, str(ADAPTIVE_DIR))

try:
    from backend.ai.translator import translate_paragraph  # type: ignore[import]
except Exception as e:
    print(f"Warning: Could not import translator: {e}")
def translate_paragraph(text, source_lang, target_lang):
        return {"translated_text": "Translator unavailable (import failed)."}


def build_prompt(topics, days, level, language):
    return f"""
You are a study planner generator.

Return ONLY valid JSON. No markdown, no extra text.

Schema:
{{
  "meta": 
    "topics": "<string>",
    "duration_days": <number>,
    "level": "<string>",
    "language": "<string>"
  ,
  "plan": [
    
      "day": 1,
      "title": "Day 1 — ...",
      "topic": "...",
      "checklist": ["...", "..."],
      "practice": "...",
      "status": "Not started"
    
  ]
}}

Rules:
- Generate exactly {days} days.
- Status must be exactly "Not started" for all days.
- checklist must be an array of 3 to 5 short items.
- practice must be 1 short sentence.
- Write in {language}.
- Level: {level}.
- Topics: {topics}
""".strip()

def ollama_generate_json(prompt):
    payload = {
        "model": MODEL,
        "prompt": prompt,
        "stream": False,
        "options": {"temperature": 0.4}
    }
    r = requests.post(OLLAMA_URL, json=payload, timeout=120)
    r.raise_for_status()
    text = r.json().get("response", "").strip()

    # Try to parse JSON directly
    try:
        return json.loads(text)
    except:
        # If model adds extra text, try to extract first JSON object
        start = text.find("{")
        end = text.rfind("}")
        if start != -1 and end != -1 and end > start:
            return json.loads(text[start:end+1])
        raise ValueError("Model did not return valid JSON.")

@app.route("/planner")
def planner_page():
    return render_template("planner.html")

@app.route("/api/plan", methods=["POST"])
def create_plan():
    data = request.get_json(force=True)
    topics = data.get("topics", "").strip()
    days = int(data.get("days", 10))
    level = data.get("level", "Beginner")
    language = data.get("language", "English")

    if not topics:
        return jsonify({"error": "topics is required"}), 400
    if days < 1 or days > 60:
        return jsonify({"error": "days must be 1..60"}), 400

    prompt = build_prompt(topics, days, level, language)
    result = ollama_generate_json(prompt)

    # Basic validation
    if "plan" not in result or not isinstance(result["plan"], list):
        return jsonify({"error": "Invalid JSON returned by model"}), 500

    return jsonify(result)


# ============================================
# TRANSLATOR ROUTE (Using Gemini API)
# ============================================
@app.route("/translator", methods=["GET", "POST"])
def translator():
    translated_text = None
    paragraph = ""
    source = ""
    target = ""
    model_used = ""

    if request.method == "POST":
        paragraph = (request.form.get("text") or "").strip()
        source = (request.form.get("source") or "").strip()
        target = (request.form.get("target") or "").strip()

        if paragraph and source and target:
            try:
                result = translate_paragraph(paragraph, source, target)
                translated_text = result.get("translated_text", "Translation error occurred.")
                model_used = result.get("model", "")
            except Exception as e:
                translated_text = f"Translator error: {str(e)}"
        else:
            translated_text = "Please enter text, source language, and target language."

    return render_template(
        "translator.html",
        translated_text=translated_text,
        text=paragraph,
        source=source,
        target=target,
        model_used=model_used
    )


if __name__ == "__main__":
    # If you need port 8000:
    app.run(host="127.0.0.1", port=8000, debug=True)
