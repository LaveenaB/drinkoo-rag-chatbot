# DRINKOO RAG Chatbot Capstone

A Python-centric FastAPI website for DRINKOO beverages with a grounded RAG chatbot,
authentication, image upload, and a comprehensive test suite.

Built as part of the CloudThat GitHub Copilot Training Program.

---

## Project Structure

```
Capstone project/
├── Backend/              # FastAPI app
│   ├── main.py           # App entry point
│   ├── requirements.txt
│   └── app/
│       ├── config.py     # Settings from env vars
│       ├── database.py   # SQLite helpers (parameterized queries)
│       ├── security.py   # Password hashing, session management
│       ├── chatbot/      # RAG retrieval + OpenRouter client
│       └── routes/       # auth, chatbot, upload, status
├── Frontend/             # HTML/CSS/JS pages
│   ├── index.html        # Login + Signup
│   ├── chat.html         # Chatbot interface
│   ├── upload.html       # Image upload
│   ├── status.html       # System health
│   └── static/           # CSS + JS
├── Database/             # SQLite schema, seed data, Text2SQL examples
├── Tests/                # pytest suite
├── Reports/              # Security report + self-evaluation
├── Security/             # Security controls documentation
├── Observability/        # Monitoring notes + health endpoint docs
├── ADLC/                 # AI-assisted SDLC evidence
├── scripts/              # PR evaluation script
├── .github/              # Copilot instructions
├── prompt.md             # OpenRouter model name + final prompt
├── .env.example          # Environment variable template
└── README.md             # This file
```

---

## Prerequisites

- Python 3.11+
- pip

---

## Setup

### 1. Clone and navigate to the capstone folder

```bash
cd "Capstone project"
```

### 2. Create a virtual environment

```bash
python -m venv .venv
.venv\Scripts\activate      # Windows
# source .venv/bin/activate  # macOS/Linux
```

### 3. Install dependencies

```bash
pip install -r Backend/requirements.txt
```

### 4. Configure environment variables

Copy `.env.example` to `.env` and fill in your values:

```bash
copy .env.example .env   # Windows
# cp .env.example .env   # macOS/Linux
```

**Required:**
```
OPENROUTER_API_KEY=your_openrouter_api_key_here
OPENROUTER_MODEL=meta-llama/llama-3.3-8b-instruct:free
```

**Never commit `.env` to version control.**

### 5. Initialize the database

The database is auto-initialized on first startup. To manually initialize:

```bash
cd Database
sqlite3 drinkoo.db < schema.sql
sqlite3 drinkoo.db < seed_data.sql
cd ..
```

---

## Running the Application

```bash
cd Backend
uvicorn main:app --reload --port 8000
```

Open your browser at:
- **Login / Sign Up:** http://localhost:8000/
- **Chatbot:** http://localhost:8000/chat-page
- **Image Upload:** http://localhost:8000/upload-page
- **System Status:** http://localhost:8000/status-page
- **API Docs (Swagger):** http://localhost:8000/docs

---

## API Endpoints

| Method | Path | Auth | Description |
|--------|------|------|-------------|
| POST | `/auth/signup` | No | Register new user |
| POST | `/auth/login` | No | Login and get session token |
| GET | `/auth/me` | Yes | Get current user info |
| POST | `/auth/logout` | Yes | Invalidate session |
| POST | `/chatbot/message` | Yes | Send message to RAG chatbot |
| POST | `/upload/image` | Yes | Upload product image |
| GET | `/status/health` | No | System health check |
| GET | `/status/ping` | No | Liveness probe |

---

## Running Tests

```bash
cd "Capstone project"
pytest Tests/ -v
```

With coverage:

```bash
pytest Tests/ -v --cov=Backend/app --cov-report=html
```

---

## Running the PR Evaluation Script

```bash
python scripts/evaluate_submission.py --repo . --min-score 70
```

---

## Database Schema

Eight tables covering the DRINKOO chatbot use case:

| Table | Purpose |
|-------|---------|
| `users` | Registered user accounts |
| `products` | Beverage product catalogue |
| `ingredients` | All possible ingredients |
| `product_ingredients` | Many-to-many product ↔ ingredient |
| `orders` | Customer orders |
| `support_articles` | Knowledge base for RAG |
| `promotions` | Active and historical promotions |
| `chat_sessions` | Chat history audit log |

See `Database/text2sql_examples.md` for 10 sample NL→SQL queries (100% correctness).

---

## RAG Chatbot

The chatbot uses a retrieval-augmented generation (RAG) pipeline:

1. **Retrieval:** Keyword-based SQL queries fetch grounded context from the DRINKOO database.
2. **Injection Guards:** Pattern matching blocks prompt injection and SQL misuse attempts.
3. **Generation:** Retrieved context is injected into the system prompt sent to OpenRouter.
4. **Grounding:** The model is instructed to answer only from retrieved context.

OpenRouter model: `meta-llama/llama-3.3-8b-instruct:free`  
Final prompt: see `prompt.md`

---

## Security

- Passwords hashed with SHA-256 (production upgrade: bcrypt)
- Session tokens: `secrets.token_urlsafe(32)` (256-bit entropy)
- Protected routes: `Depends(get_current_session)`
- Image uploads: content-type whitelist + 5 MB size limit + UUID-safe filenames
- SQL: parameterized queries only
- Prompt injection: two-layer defense (pre-filter + system prompt rules)

See `Reports/security-test-report.md` for the full security test report.

---

## Submission

1. Create a branch with your name: `git checkout -b your-name`
2. Commit your work: `git add . && git commit -m "Complete DRINKOO capstone"`
3. Push: `git push -u origin your-name`
4. Open a Pull Request to the main repository.
