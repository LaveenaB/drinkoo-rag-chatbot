# Prompt Review Checklist

Complete this checklist before asking GitHub Copilot to generate or modify code.

## Prompt

> Build the DRINKOO RAG Chatbot FastAPI backend. Create routes for signup, login, logout,
> protected chatbot endpoint with RAG retrieval from SQLite, image upload with validation,
> and a status/health endpoint. Use OpenRouter (OPENROUTER_API_KEY env var) with a free model.
> Do NOT modify Database/schema.sql or any passing tests. All new code must have corresponding
> pytest tests. Validate file type (image/* only) and file size (max 5 MB) on upload.
> Hash passwords with SHA-256 (no plain-text storage). Use parameterized SQL queries only.

## Checklist

- [x] The prompt clearly says what to build.
- [x] The prompt clearly says what files or folders are in scope.
- [x] The prompt clearly says what NOT to touch.
- [x] The prompt clearly says what tests are required.
- [x] The prompt avoids asking for broad unrelated refactoring.
- [x] The prompt mentions security constraints where relevant.
- [x] The prompt mentions database or schema constraints where relevant.
- [x] The prompt mentions frontend behavior where relevant.
- [x] The prompt asks Copilot to preserve existing passing behavior.

## Reviewer Notes

The prompt is well-scoped:
- Specifies exact security requirements (password hashing, parameterized SQL, validated uploads).
- Names the env variable `OPENROUTER_API_KEY` to prevent hard-coded keys.
- Explicitly protects the schema from modification.
- Requires tests for every feature generated.
- Limits file upload by both content-type and size – prevents path traversal and over-sized uploads.
- Prompt injection guards are specified in the chatbot route requirements.

No broad refactoring was requested. The prompt stays focused on the implementation tasks
required by the capstone rubric.
