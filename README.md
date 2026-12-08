# Vakyora AI

**Vakyora AI — Multilingual Document Understanding Workspace**

A free, browser-based document intelligence workspace created by **Aishwariya**. Upload PDF, DOCX and TXT files, explore their contents, ask questions and create summaries — without creating an account.

## What it does
- No login, registration, passwords or admin dashboard.
- Upload PDF, DOCX and TXT files (up to 10 MB per file).
- Extract readable text in the browser.
- Ask questions about uploaded documents and inspect relevant source passages.
- Ask questions in English or Kannada; browser AI availability depends on device support.
- Generate concise extractive summaries.
- Find documents with similar text.
- Review basic document text-quality signals.
- Search, manage and delete files in your workspace.

## Free public demo

Open the GitHub Pages website:

https://aishwarya-rgowda.github.io/IntelliDoc-AI/

The public demo runs in the browser. No account or paid API key is required. Uploaded documents and workspace data stay in the current browser session and are not synced between devices. Clearing browser data or closing the session may remove the workspace.

## Run locally

Python 3.10+ recommended.

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements-dev.txt
uvicorn app.main:app --reload
```

Open http://127.0.0.1:8000. The FastAPI wrapper serves the static workspace and a health check; document processing in the public demo happens in the browser.

## Important limitations
- This project intentionally has no user accounts, login, registration, admin panel or cloud document storage.
- Document understanding uses browser-side extraction and lightweight retrieval. It is not a hosted large-language-model service and does not guarantee generated answers.
- Browser-based local AI requires a compatible browser/device and may take time to download its model. If unavailable, the app should use its built-in text-matching fallback.
- Scanned PDFs may not contain extractable text. OCR is not guaranteed in the public demo.
- Files are not uploaded to a server. Do not expect documents to appear on another device.

## Tests

```powershell
pytest -q
```

## Privacy

No account credentials are collected. Do not upload sensitive or confidential documents to a shared/public device.
