import logging
from pathlib import Path

from fastapi import FastAPI, Request
from fastapi.responses import FileResponse, JSONResponse
from fastapi.middleware.gzip import GZipMiddleware

STATIC_DIR = Path(__file__).resolve().parent.parent / "static"
INDEX_FILE = STATIC_DIR / "index.html"

SECURITY_HEADERS = {
    "X-Content-Type-Options": "nosniff",
    "X-Frame-Options": "DENY",
    "Referrer-Policy": "no-referrer",
    "Strict-Transport-Security": "max-age=31536000",
    "Permissions-Policy": "camera=(), microphone=(), geolocation=()",
}

logger = logging.getLogger("balonowa_tabliczka")
logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s %(message)s")

app = FastAPI(docs_url=None, redoc_url=None, openapi_url=None)
app.add_middleware(GZipMiddleware, minimum_size=1000)


@app.middleware("http")
async def add_security_headers(request: Request, call_next):
    try:
        response = await call_next(request)
    except Exception:
        logger.exception("Unhandled error for %s", request.url.path)
        response = JSONResponse({"error": "internal"}, status_code=500)
    response.headers.update(SECURITY_HEADERS)
    return response


@app.get("/health")
def health() -> dict:
    return {"status": "ok", "index": INDEX_FILE.is_file()}


@app.get("/")
def index():
    if not INDEX_FILE.is_file():
        logger.error("Missing game file: %s", INDEX_FILE)
        return JSONResponse({"error": "game file missing"}, status_code=503)
    return FileResponse(INDEX_FILE, media_type="text/html", headers={"Cache-Control": "no-cache"})
