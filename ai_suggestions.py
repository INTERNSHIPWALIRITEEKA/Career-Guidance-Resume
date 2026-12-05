import os
import json
import urllib.request
import urllib.error

def generate_ai_response(prompt, profile_context=""):
    api_key = os.getenv("GEMINI_API_KEY", "").strip()
    model = os.getenv("GEMINI_MODEL", "gemini-2.0-flash").strip()
    if not api_key:
        return ("Generative AI is not configured. Add GEMINI_API_KEY to your local .env file. "
                "The resume parser, skill extraction, career recommendations and job matching still work.")
    safe_prompt = (
        "You are a career guidance assistant. Be practical and honest. "
        "Never invent qualifications, experience, projects or achievements. "
        "Clearly label suggestions as suggestions.\n\n"
        f"Candidate context:\n{profile_context[:7000]}\n\n"
        f"User request:\n{prompt[:4000]}"
    )
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={api_key}"
    payload = {"contents": [{"parts": [{"text": safe_prompt}]}],
               "generationConfig": {"temperature": 0.4, "maxOutputTokens": 900}}
    request = urllib.request.Request(url, data=json.dumps(payload).encode("utf-8"),
                                     headers={"Content-Type": "application/json"}, method="POST")
    try:
        with urllib.request.urlopen(request, timeout=25) as response:
            data = json.loads(response.read().decode("utf-8"))
        return data["candidates"][0]["content"]["parts"][0]["text"]
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")[:500]
        return f"Gemini API error ({exc.code}). Check model name, API key and quota. Details: {detail}"
    except Exception as exc:
        return f"Could not contact Gemini API: {exc}"
