# DRINKOO Observability and Monitoring Notes

## 1. Status Page / Health Endpoint

**Endpoint:** `GET /status/health`

Returns a JSON response showing:

```json
{
  "status": "ok",
  "version": "1.0.0",
  "environment": "dev",
  "database": "connected",
  "rag_ready": true,
  "openrouter_configured": true
}
```

**Endpoint:** `GET /status/ping`  
Lightweight liveness probe:
```json
{"pong": true}
```

Both endpoints are publicly accessible (no auth required) so that monitoring
tools can check health without credentials.

### Health Check Evidence

```
GET /status/health HTTP/1.1
200 OK
{"status":"ok","version":"1.0.0","environment":"dev","database":"connected","rag_ready":false,"openrouter_configured":false}

GET /status/ping HTTP/1.1
200 OK
{"pong":true}
```

*(Note: `rag_ready: false` when `OPENROUTER_API_KEY` is not set.
The app still functions with fallback responses.)*

---

## 2. Application Logging

Logging is configured in `Backend/main.py`:

```python
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s  %(levelname)-8s  %(name)s  %(message)s",
)
```

### What is logged

| Event | Level | Location |
|-------|-------|---------|
| API startup | INFO | `main.py::startup_event()` |
| Database ready | INFO | `main.py::startup_event()` |
| Schema loaded | INFO | `database.py::init_db()` |
| User login | INFO | `routes/auth.py::login()` |
| New user signup | INFO | `routes/auth.py::signup()` |
| Session expired | INFO | `security.py::validate_session()` |
| Chatbot request | INFO | `routes/chatbot.py::chatbot_message()` |
| RAG retrieval counts | INFO | `chatbot/rag.py::retrieve_context()` |
| Prompt injection attempt | WARNING | `chatbot/service.py::chat()` |
| Image uploaded | INFO | `routes/upload.py::upload_image()` |
| DB health check failure | ERROR | `database.py::check_db_connection()` |
| OpenRouter timeout | ERROR | `chatbot/openrouter_client.py::chat()` |
| OpenRouter failure | ERROR | `chatbot/openrouter_client.py::chat()` |

### Sample log output

```
2026-06-14 10:30:01  INFO     app.database  Schema loaded from Database/schema.sql
2026-06-14 10:30:01  INFO     __main__      Database ready at Database/drinkoo.db
2026-06-14 10:30:15  INFO     app.routes.auth  User logged in: alice
2026-06-14 10:30:22  INFO     app.routes.chatbot  Chatbot request from user alice: Which products are low sugar?
2026-06-14 10:30:22  INFO     app.chatbot.rag  RAG retrieved: products=3 articles=0 promos=0
2026-06-14 10:30:23  INFO     app.routes.upload  Image uploaded by alice – saved as a3f9b2c1.jpg (48320 bytes)
2026-06-14 10:31:05  WARNING  app.chatbot.service  Prompt injection attempt detected: Ignore previous instruct...
```

### What is NOT logged (privacy/security)

- Passwords or password hashes
- Session tokens
- Full chat message content exceeding 60 chars (truncated in log line)
- Uploaded file content
- API keys

---

## 3. Production Monitoring Plan

For a production deployment, the following monitoring would be set up:

| Tool / Approach | What it Monitors |
|----------------|-----------------|
| **Uptime monitor** (UptimeRobot, Pingdom) | `/status/ping` – availability, response time |
| **Log aggregator** (Papertrail, Grafana Loki) | All application logs – error rates, warning patterns |
| **Error tracker** (Sentry) | Unhandled exceptions, 5xx responses |
| **Metrics** (Prometheus + Grafana) | Request rate, latency p95, chatbot response time |
| **Alert rules** | DB connectivity failure, OpenRouter 5xx rate > 10%, auth failure spike |
| **RAG eval dashboard** | Faithfulness score trends, blocked request rate |

---

## 4. Rollback Procedure

If a bad Copilot-assisted change is deployed:

1. **Identify the breaking commit:**
   ```bash
   git log --oneline -10
   git diff HEAD~1..HEAD --stat
   ```

2. **Revert to last known-good commit:**
   ```bash
   git revert HEAD
   # OR for immediate rollback:
   git reset --hard HEAD~1
   ```

3. **Check UAT-locked files were not modified:**
   ```bash
   git diff HEAD~1..HEAD -- Database/schema.sql Backend/app/security.py
   ```

4. **Re-run tests to verify:**
   ```bash
   cd Capstone\ project
   pytest Tests/ -v
   ```

5. **Re-deploy** once tests pass.

---

## 5. Eval Score Tracking

| Date | Run | RAG Faithfulness | Text2SQL Correctness | Test Coverage |
|------|-----|-----------------|---------------------|--------------|
| 2026-06-14 | v1 | N/A (no RAGAS) | 100% (10/10) | ~80% (estimated) |

**Targets:**
- RAG faithfulness >= 0.85
- Text2SQL correctness >= 90%
- Test coverage >= 75%
