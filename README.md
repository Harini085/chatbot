# 🤖 Chatbot — Groq + LLaMA 3.3 70B

A simple AI chatbot with a minimal web frontend, powered by the Groq API and Meta's LLaMA 3.3 70B model.

##  Features

- Real-time chat interface in the browser
- Powered by LLaMA 3.3 70B via Groq API
- Built-in safety filters (blocks harmful content)
- Crisis detection with helpline response (iCall: 9152987821)
- Rate limiting to prevent API abuse
- Conversation history with automatic trimming
- Chat logging to `chat_log.txt`



##  Project Structure

```
chatbot/
├── app.py               # Flask server + ChatBot logic
├── templates/
│   └── index.html       # Chat UI (pure HTML + JS)
├── .env                 # Your API key (never pushed to GitHub)
├── .gitignore           # Excludes .env, logs, cache
└── README.md
```



##  Setup & Installation

### 1. Clone the repository

```bash
git clone https://github.com/Harini085/chatbot.git
cd chatbot
```

### 2. Install dependencies

```bash
pip install flask groq python-dotenv
```

### 3. Create a `.env` file

Create a file named `.env` in the project root:

```
GROQ_API_KEY=your_groq_api_key_here
```

Get your free API key at  https://console.groq.com

### 4. Run the app

```bash
python app.py
```

### 5. Open in browser

```
http://127.0.0.1:5000
```



##  Environment Variables

| `GROQ_API_KEY` | Your Groq API key from console.groq.com |

>  use `.env`.

---

##  Model Details

 Provider - Groq 
 Model    - `llama-3.3-70b-versatile` 
 Max tokens - 1024 
 Temperature - 0.7 
 Request timeout - 15 seconds 


##  Safety Features

- **Blocked terms** — Requests containing harmful content are rejected immediately
- **Crisis detection** — Messages indicating self-harm trigger a helpline response
- **Rate limiting** — Minimum 1.5s between requests
- **History trimming** — Keeps only the last 10 messages to manage context



##  How to Push Updates to GitHub

After making any changes:

```bash
git add .
git commit -m "describe your change"
git push
```

---

##  Dependencies

- [Flask](https://flask.palletsprojects.com/) — Web framework
- [Groq](https://console.groq.com/) — LLM API provider
- [python-dotenv](https://pypi.org/project/python-dotenv/) — Load `.env` variables

*Harini** — [github.com/Harini085](https://github.com/Harini085)
