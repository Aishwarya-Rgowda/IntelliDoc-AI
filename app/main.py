from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from app.config import APP_NAME, BASE_DIR

app = FastAPI(
    title=APP_NAME,
    version="1.2.0",
    description="Free browser-based document workspace. No accounts, login or admin dashboard.",
)

@app.get("/api/health", tags=["System"])
def health():
    return {"status": "ok", "application": APP_NAME, "version": app.version}

@app.get("/", include_in_schema=False)
def root():
    from fastapi.responses import FileResponse
    return FileResponse(BASE_DIR / "frontend" / "index.html")

app.mount("/static", StaticFiles(directory=BASE_DIR / "frontend"), name="static")
