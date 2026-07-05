# RailwayAI 🚆

An intelligent, voice-enabled Indian Railways information assistant. Ask about
train timings, platforms, routes, and classes — by voice or text — and get a
natural, conversational answer powered by Claude.

Built as a focused, end-to-end AI system: speech input → LLM reasoning over
structured data → speech output.

## Why this project

Ninja Media Creations works at the intersection of AI and large-scale
information/media problems. Indian Railways is one of the largest,
messiest, most human-facing information systems in the country — millions
of people every day trying to get a simple answer ("which platform, what
time?") out of a system that isn't built for conversation. RailwayAI is a
small proof-of-concept for how an LLM can sit on top of structured data and
make that information genuinely conversational, in any language a user
prefers.

## Architecture

```
[Voice Input] → [SpeechRecognition (Google STT)] → [Flask API]
      → [Search Logic over Train Database] → [Claude 3.5 Sonnet + System Prompt + Context]
      → [pyttsx3 Text-to-Speech] → [Voice Output]
```

The system also works purely over text via the `/query` endpoint, so it can
be tested and integrated without a microphone.

## Tech stack

| Layer            | Technology                          |
|------------------|--------------------------------------|
| Backend          | Flask 3.0.0                          |
| LLM              | Anthropic Claude (claude-3-5-sonnet) |
| Speech-to-text   | SpeechRecognition 3.10.0 (Google STT)|
| Text-to-speech   | pyttsx3 2.90 (offline)               |
| Data             | In-memory mock database (10 trains)  |
| Config           | python-dotenv                        |

## Project structure

```
RailwayAI/
├── app.py                    # Flask app & routes
├── ai_logic.py                # Claude API integration + system prompt
├── search_logic.py            # Query matching over the train database
├── trains_database.py         # Mock data: 10 sample Indian trains
├── speech_module.py           # Speech-to-text (mic input)
├── voice_output_module.py     # Text-to-speech (spoken output)
├── requirements.txt
├── .env.example                # Template for API key
├── .gitignore
└── README.md
```

## Setup

1. Clone the repo and move into it:
   ```bash
   git clone <your-repo-url>
   cd RailwayAI
   ```

2. Create a virtual environment and install dependencies:
   ```bash
   python -m venv venv
   source venv/bin/activate   # on Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

3. Copy `.env.example` to `.env` and add your Anthropic API key:
   ```bash
   cp .env.example .env
   ```
   Get a key from [console.anthropic.com](https://console.anthropic.com).

4. Run the app:
   ```bash
   python app.py
   ```
   The API will be live at `http://localhost:5000`.

## API Endpoints

### `GET /health`
Health check. Returns `{"status": "ok"}`.

### `GET /trains`
Returns the full list of trains in the mock database.

### `GET /trains/<train_number>`
Returns a single train's details by train number (e.g. `/trains/12621`).

### `POST /query`
Text-based query.
```json
{ "query": "When does the Tamil Nadu Express leave Chennai?" }
```
Returns:
```json
{ "query": "...", "response": "The Tamil Nadu Express (12621) departs Chennai Central at 22:00 from platform 3, arriving New Delhi at 07:15." }
```

### `POST /voice-query`
Triggers microphone capture on the machine running the server, sends the
recognized speech to Claude, and speaks the response aloud via TTS. Also
returns the text in the response body.

## Design notes / trade-offs

- **Mock database over real API**: the 10-train dataset is intentionally
  simple so the focus stays on the AI/voice pipeline, not on API integration
  plumbing. Swapping in a real Indian Railways / NTES feed only requires
  changing `trains_database.py` — `search_logic.py` and `ai_logic.py` don't
  need to know the difference.
- **Keyword matching over embeddings**: `search_logic.py` uses simple
  keyword overlap to decide which trains to hand to Claude as context. This
  was a deliberate scope choice for the time available — a natural next
  step would be embedding-based retrieval for more robust matching.
- **Offline TTS**: pyttsx3 was chosen over a cloud TTS API so voice output
  doesn't add extra latency or cost on top of the Claude call.

## Roadmap

- Replace mock database with a real railway data API
- Add multilingual STT/TTS (Tamil, Hindi, etc.)
- Embedding-based retrieval for more accurate train matching
- Ticket booking / PNR status integration
- Deploy behind a small web UI

## Author

Sudharsan G | AI Engineer , 

St. Thomas College, Chennai.
