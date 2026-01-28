from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

app = FastAPI()

templates = Jinja2Templates(directory="templates")
app.mount("/static", StaticFiles(directory="static"), name="static")

NEWS = []
ALERTS = []

@app.get("/", response_class=HTMLResponse)
async def dashboard(request: Request):
    return templates.TemplateResponse(
        "index.html",
        {"request": request, "news": NEWS[:50], "alerts": ALERTS[:50]}
    )

@app.get("/api/news")
async def api_news():
    return NEWS[:100]

@app.get("/api/alerts")
async def api_alerts():
    return ALERTS[:100]

@app.post("/internal/push")
async def internal_push(payload: dict):
    if payload["type"] == "news":
        NEWS.insert(0, payload["data"])
    else:
        ALERTS.insert(0, payload["data"])
    return {"status": "ok"}
