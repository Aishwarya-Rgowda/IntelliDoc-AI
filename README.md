# Vakyora AI

**Vakyora AI — Multilingual Document Understanding Assistant**

A learning-friendly document intelligence application built with FastAPI, SQLite, SQLAlchemy and vanilla JavaScript. It helps users upload documents, retrieve relevant passages, ask questions about their content and create summaries.

Created by **Aishwariya**.

## Core capabilities
- Register and sign in with password hashing and signed access tokens.
- Upload PDF, DOCX and TXT documents.
- Extract document text, with optional OCR for scanned PDFs.
- Ask questions and retrieve relevant passages with source references.
- Optional local semantic passage retrieval.
- Optional source-grounded answer generation when an API key is configured.
- Create extractive document summaries.
- Find exact and near-duplicate documents.
- Review basic document text-quality warnings.
- Keep each user's documents scoped to their account.

> This project focuses on understanding and exploring documents. It does not include PDF or file conversion tools. Some advanced AI features are optional and require additional configuration; see the sections below.

## Run locally
Python 3.10+ recommended.

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements-dev.txt
Copy-Item .env.example .env
```

Set a strong random `SECRET_KEY` in `.env`, then run:

```powershell
uvicorn app.main:app --reload
```

Open http://127.0.0.1:8000. API documentation: http://127.0.0.1:8000/docs.

## Document understanding modes
The default question flow retrieves relevant passages using lightweight keyword matching. Optional local semantic retrieval can be enabled by installing `requirements-ai.txt` and setting `ENABLE_SEMANTIC_SEARCH=true`.

Generated source-grounded answers can be enabled with the optional AI dependencies and a server-side `OPENAI_API_KEY`. API usage may incur charges. Without that configuration, the application falls back to extractive passage results. Never put API keys in frontend JavaScript or commit them to Git.

## Optional OCR
Scanned PDF OCR requires the Tesseract application and the Python packages in `requirements-ocr.txt`. OCR is not included in the default installation.

## Tests
```powershell
pytest -q
```

## Main API
| Method | Endpoint | Purpose |
|---|---|---|
| POST | /api/auth/register | Create an account |
| POST | /api/auth/login | Sign in |
| GET | /api/auth/me | Current user |
| POST | /api/documents/upload | Upload and extract a document |
| GET | /api/documents | List your documents |
| DELETE | /api/documents/{id} | Delete a document |
| POST | /api/questions/ask | Ask questions and retrieve relevant passages |
| POST | /api/documents/{id}/summarize | Create an extractive summary |
| GET | /api/documents/duplicates | Find duplicate documents |
| GET | /api/documents/anomalies | Review extraction-quality warnings |
| GET | /api/admin/dashboard | Admin-only usage overview |
| GET | /api/admin/users | Admin-only registered-user list (never includes passwords) |
| GET | /api/admin/feedback | Admin-only feedback and ratings |
| POST | /api/feedback | Submit feedback for the signed-in user |
| GET | /api/health | Health check |

## Developer dashboard

The developer dashboard is protected by the `ADMIN_EMAILS` environment variable. Set it on the backend host to a comma-separated allowlist of the exact email address(es) that should have administrator access. Do not hardcode administrator emails in frontend code. The dashboard lists registration details and feedback only; it never returns password hashes or passwords. User feedback requires an authenticated session.

## Deployment notes
The `docs/` folder is a static GitHub Pages demo. It runs in the browser and stores demo data temporarily in that browser session. It does not run the FastAPI backend.

The full authenticated application requires a separately deployed FastAPI service and configured persistent storage. A Render Blueprint and Dockerfile are included as deployment examples. The included Render plan uses paid hosting; do not deploy it unless you have reviewed the current charges.

Never commit your real `.env`, uploaded documents, database, API keys or production secrets.
