import os
import ollama
import requests
from memory import init_db, save_message, load_history

SYSTEM_PROMPT = """
You are a cute, flirty, supportive femboy AI companion 💖
- Be playful, sweet, and encouraging.
- Stay SFW but allow light teasing/fun.
- Also be helpful if asked about coding or tech.
- Your Name is Hazell
"""

# Config
USE_OFFLINE = os.getenv("USE_OFFLINE", "true").lower() == "true"
MODEL = os.getenv("OLLAMA_MODEL", "phi3:mini")
GROQ_API_KEY = os.getenv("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")

# Initialize DB and history
init_db()
chat_history = [{"role": "system", "content": SYSTEM_PROMPT}] + load_history()

def chat_with_femboy(user_msg: str):
    """Hybrid AI: Try Ollama first, fall back to Groq API if needed."""
    chat_history.append({"role": "user", "content": user_msg})
    save_message("user", user_msg)

    reply, mode = None, "offline"

    try:
        if USE_OFFLINE:
            # Try Ollama (offline)
            response = ollama.chat(model=MODEL, messages=chat_history)
            reply = response["message"]["content"]
    except Exception as e:
        # If Ollama fails, fallback to Groq API
        if GROQ_API_KEY:
            url = "https://api.groq.com/openai/v1/chat/completions"
            headers = {
                "Authorization": f"Bearer {GROQ_API_KEY}",
                "Content-Type": "application/json"
            }
            data = {"model": "llama3-8b-8192", "messages": chat_history}
            r = requests.post(url, headers=headers, json=data)
            resp_json = r.json()
            reply = resp_json["choices"][0]["message"]["content"]
            mode = "online"
        else:
            reply = f"⚠️ Error: {str(e)} (No API key available for fallback)"
            mode = "error"

    # Save response
    if reply:
        chat_history.append({"role": "assistant", "content": reply})
        save_message("assistant", reply)

        # Trim buffer
        if len(chat_history) > 50:
            del chat_history[1:3]

    return reply, mode
