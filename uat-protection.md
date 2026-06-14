# AI Scope Statement

Complete this before using GitHub Copilot for a coding session.

## Task

Building the DRINKOO RAG Chatbot capstone: FastAPI backend with auth, chatbot, image upload,
status endpoints; SQLite database with 8 tables; HTML/CSS/JS frontend; pytest test suite;
security report; observability notes; ADLC evidence.

## Files In Scope

```text
Backend/
Frontend/
Database/
Tests/
Reports/
Security/
Observability/
prompt.md
README.md
.env.example
```

## Files Out Of Scope

```text
Database/schema.sql          (after UAT approval – do not modify table structure)
Tests/                       (after tests are passing – do not delete or weaken tests)
ADLC/                        (these evidence files – do not overwrite existing content)
.github/copilot-instructions.md
```

## UAT-Locked Items

```text
Database/schema.sql          – Table structure locked after schema review
Tests/test_auth.py           – Auth tests locked after first passing run
Tests/test_schema.py         – Schema tests locked after DB review
Backend/app/security.py      – Password hashing logic – do not change hash algorithm
Backend/app/chatbot/rag.py   – Injection guard patterns – do not weaken
```

## Test Requirements

- All pytest tests in Tests/ must pass before PR submission.
- Coverage must not decrease after any Copilot-generated code is added.
- Text2SQL correctness: >= 90% on sample questions in Database/text2sql_examples.md.
- RAG faithfulness: >= 0.85 (grounded answers based on DB context).

## Review Notes

After each Copilot coding session, run:

```bash
git diff --stat HEAD
```

Confirm only the expected files changed. No unintended modifications to locked files.

**Session 1 – Backend + Database setup:**
Changed files: Backend/main.py, Backend/app/*, Database/schema.sql, Database/seed_data.sql
Unexpected changes: None

**Session 2 – Frontend pages:**
Changed files: Frontend/*.html, Frontend/static/*
Unexpected changes: None

**Session 3 – Tests:**
Changed files: Tests/*.py
Unexpected changes: None
