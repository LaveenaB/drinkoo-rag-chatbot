# GitHub Copilot Instructions

## Project

DRINKOO RAG Chatbot Capstone – a Python-centric FastAPI website for DRINKOO beverages.
The app includes:
- FastAPI backend with auth (signup/login/logout), RAG chatbot, image upload, and status routes
- SQLite database (8 tables: users, products, ingredients, product_ingredients, orders, support_articles, promotions, chat_sessions)
- OpenRouter LLM integration using `OPENROUTER_API_KEY` env var with a free model
- Simple HTML/CSS/JS frontend served by FastAPI
- pytest test suite with coverage reporting

## AI Scope Statement

Copilot may help modify files in:
- `Backend/` – all Python source files
- `Frontend/` – HTML, CSS, JavaScript
- `Tests/` – adding new tests only (never deleting or weakening existing passing tests)
- `Reports/` – evidence documents
- `Observability/` – monitoring notes
- `Security/` – security checklist and report

## NEVER_MODIFY

Copilot must never modify these files:

```text
Database/schema.sql             – Table structure locked after UAT approval
Tests/test_auth.py              – Auth behavior tests locked after passing
Tests/test_schema.py            – DB schema tests locked after passing
Backend/app/security.py         – hash_password() function must not change algorithm
Backend/app/chatbot/rag.py      – Injection guard pattern lists must not be weakened
ADLC/                           – All ADLC evidence files
.github/copilot-instructions.md – This file
prompt.md                       – Final prompt locked after evaluation
```

## Coding Constraints

1. Keep the app Python-centric.
2. Use FastAPI for the backend.
3. Use simple HTML, CSS, and JavaScript for the frontend.
4. Use OpenRouter with a free model (configured via `OPENROUTER_API_KEY` env var).
5. Do not commit API keys or secrets – use environment variables only.
6. Save the final model prompt in `prompt.md`.
7. Save SQL table creation scripts in the Database folder.
8. Protect chatbot and upload routes with session authentication.
9. Validate image uploads: content type (image/* only) and file size (max 5 MB).
10. Use parameterized SQL queries only – never build query strings by concatenation.
11. Hash passwords with `hash_password()` from `app/security.py` – never store plain text.
12. Add or update tests for every new feature generated.

## Prompt Review Checklist

Before asking Copilot to generate code, confirm the prompt says:
1. What to build.
2. What not to touch.
3. What tests are required.

## Review Requirement

After every Copilot coding session, run:

```bash
git diff --stat HEAD
```

Review whether any unexpected files changed. If UAT-locked files appear in the diff,
revert them immediately before committing.
