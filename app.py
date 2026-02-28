from flask import Flask, render_template, request
import subprocess

app = Flask(__name__)


def translate_text(text, target_language):
    prompt = f"""
You are a professional translator.

Translate the following text into {target_language}.

STRICT RULES:
- Output ONLY the translated text
- Use ONLY the native script of {target_language}
- DO NOT explain
- DO NOT add notes
- DO NOT use transliteration
- If translation is not possible, still try your best

Text:
{text}
"""

    result = subprocess.run(
        ["ollama", "run", "gemma:2b"],
        input=prompt,
        text=True,
        capture_output=True,
    )

    return result.stdout.strip()


@app.route("/translate", methods=["GET", "POST"])
def translate():
    translated_text = None

    if request.method == "POST":
        text = request.form["text"]
        language = request.form["language"]
        translated_text = translate_text(text, language)

    return render_template("translate.html", translated_text=translated_text)


if __name__ == "__main__":
    app.run(debug=True)
