import requests


def ask_gemma(prompt):
    url = "http://localhost:11434/api/generate"
    data = {
        "model": "gemma:2b",
        "prompt": prompt,
        "stream": False,
    }
    try:
        response = requests.post(url, json=data, timeout=60)
        response.raise_for_status()
        body = response.json()
        return (body.get("response") or "").strip() or "No response from gemma:2b."
    except Exception:
        return "Ollama is not running. Start it with: ollama serve"
