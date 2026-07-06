from fastapi import FastAPI
from fastapi.responses import HTMLResponse
import os
from app.config import settings

from app.routes.health import router as health_router
from app.routes.chat import router as chat_router
from app.routes.location import router as location_router
from app.routes.ride import router as ride_router

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.VERSION,
    description="AI Ride Assistant API powered by Grok + Google Maps"
)

# Register Routes
app.include_router(health_router)
app.include_router(chat_router)
app.include_router(location_router)
app.include_router(ride_router)


@app.get("/", tags=["Home"])
async def home():
    return {
        "success": True,
        "app": settings.APP_NAME,
        "version": settings.VERSION,
        "message": "🚖 Ride AI Agent API is Running Successfully",
        "ui": "/ui",
        "docs": "/docs",
        "health": "/health/"
    }

@app.get("/ui", tags=["UI"], response_class=HTMLResponse)
async def serve_ui():
    template_path = os.path.join(os.path.dirname(__file__), "templates", "index.html")
    with open(template_path, "r", encoding="utf-8") as f:
        html_content = f.read()
    return HTMLResponse(content=html_content)