# AI-Powered Chatbot

An intelligent chatbot for customer support and FAQs, built with Python, NLTK, Flask, and SQLite.

## Features

- **NLP-Powered Intent Detection** — Tokenization, stopword removal, stemming via NLTK
- **Contextual Responses** — Matches user input to predefined intents with confidence scoring
- **Flask REST API** — Clean backend API for chat, feedback, history, and analytics
- **SQLite Conversation Logs** — Every message is stored with intent, confidence, and timestamp
- **User Feedback System** — Thumbs up/down on bot responses
- **Analytics Dashboard** — Message count, avg confidence, top intents, feedback stats
- **Modern Dark UI** — Responsive, scalable, lag-free single-page interface
- **Quick Action Buttons** — Pre-built FAQ shortcuts for instant answers

## Tech Stack

| Technology | Purpose |
|-----------|---------|
| Python | Core programming language |
| NLTK | NLP preprocessing (tokenize, stem, stopwords) |
| Transformers | Pre-trained model support for fallback responses |
| Flask | Web framework & REST API backend |
| SQLite | Lightweight database for conversation logs |
| HTML/CSS/JS | Frontend interface |

## Project Structure

```
AI-Powered Chatbot/
├── app.py              # Flask application (routes & API)
├── chatbot_nlp.py      # NLP model (preprocessing & intent matching)
├── database.py         # SQLite database operations
├── intents.json        # Intent definitions (patterns & responses)
├── requirements.txt    # Python dependencies
├── templates/
│   └── index.html      # Frontend UI
└── README.md
```

## Setup & Run

1. **Clone the repository**
   ```bash
   git clone https://github.com/tarsariyasahil/AI-Powered-Chatbot.git
   cd AI-Powered-Chatbot
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**
   ```bash
   python app.py
   ```

4. **Open in browser**
   ```
   http://localhost:5000
   ```

## API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/chat` | POST | Send message, get bot response |
| `/api/feedback` | POST | Submit thumbs up/down feedback |
| `/api/history` | GET | Get conversation history |
| `/api/stats` | GET | Get analytics statistics |
| `/api/clear` | POST | Clear all conversation logs |

## Created By

**Tarsariya Sahil Devshibhai (Sahil_1\*)**

- Email: sahiltarsariya1@gmail.com
- GitHub: [tarsariyasahil](https://github.com/tarsariyasahil)

*Python Developer Internship Project*
