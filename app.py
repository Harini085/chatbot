from flask import Flask, request, jsonify, render_template
from groq import Groq
import re
import time
import logging
import os
from dotenv import load_dotenv
load_dotenv()
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
# ── Config ────────────────────────────────────────────────────────────────────
MODEL_NAME      = "llama-3.3-70b-versatile"
MAX_HISTORY     = 10
RATE_LIMIT      = 1.5
REQUEST_TIMEOUT = 15

logging.basicConfig(
    filename="chat_log.txt",
    level=logging.INFO,
    format="%(asctime)s | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)

BLOCKED_TERMS = [
    "how to make a bomb", "how to make explosives",
    "how to hack", "child pornography", "csam",
]
CRISIS_TERMS = [
    "kill myself", "suicide", "want to die", "end my life", "self-harm",
]


class ChatBot:
    def __init__(self, api_key: str):
        self.client    = Groq(api_key=api_key)
        self.last_sent = 0.0
        self.history   = [
            {
                "role": "system",
                "content": (
                    "You are a helpful, friendly AI assistant. "
                    "Answer clearly and concisely. Refuse harmful requests."
                ),
            }
        ]

    def normalize(self, text):
        return re.sub(r"\s+", " ", text.lower().strip())

    def check_input(self, text):
        norm = self.normalize(text)
        for phrase in CRISIS_TERMS:
            if phrase in norm:
                return "crisis", phrase
        for phrase in BLOCKED_TERMS:
            if phrase in norm:
                return "blocked", phrase
        return None, None

    def trim_history(self):
        system = self.history[:1]
        recent = self.history[1:]
        if len(recent) > MAX_HISTORY:
            self.history = system + recent[-MAX_HISTORY:]

    def _rate_check(self):
        elapsed = time.time() - self.last_sent
        if elapsed < RATE_LIMIT:
            wait = round(RATE_LIMIT - elapsed, 1)
            return f"⏳ Please wait {wait}s before sending another message."
        return None

    def send(self, user_input: str) -> str:
        user_input = user_input.strip()
        if not user_input:
            return "Please type something!"

        if msg := self._rate_check():
            return msg

        kind, phrase = self.check_input(user_input)
        if kind == "crisis":
            logging.info(f"CRISIS | input={user_input!r}")
            return (
                "I'm concerned about you. You're not alone — "
                "please reach out to iCall: 9152987821 💙"
            )
        if kind == "blocked":
            logging.info(f"BLOCKED | phrase={phrase!r} | input={user_input!r}")
            return "🚫 I can't help with that. Try asking me something else!"

        self.history.append({"role": "user", "content": user_input})
        self.trim_history()

        try:
            response = self.client.chat.completions.create(
                model=MODEL_NAME,
                messages=self.history,
                max_tokens=1024,
                temperature=0.7,
                timeout=REQUEST_TIMEOUT,
            )
            reply = response.choices[0].message.content
            self.history.append({"role": "assistant", "content": reply})
            self.last_sent = time.time()
            logging.info(f"USER={user_input!r} | BOT={reply[:80]!r}...")
            return reply
        except TimeoutError:
            self.history.pop()
            return "⚠️ Request timed out. Please try again."
        except ConnectionError:
            self.history.pop()
            return "⚠️ Network error. Check your connection and retry."
        except Exception as e:
            self.history.pop()
            return f"⚠️ Something went wrong: {e}"


# ── Flask app ─────────────────────────────────────────────────────────────────
app = Flask(__name__)
bot = ChatBot(api_key=GROQ_API_KEY)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    user_input = data.get("message", "").strip()
    reply = bot.send(user_input)
    return jsonify({"reply": reply})


if __name__ == "__main__":
    app.run(debug=True)
