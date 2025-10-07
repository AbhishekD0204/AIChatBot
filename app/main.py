from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from dotenv import load_dotenv
import os

from app.routes import router as chat_router

load_dotenv()

app = FastAPI(
    title="AI Chatbot API",
    description="A multi-provider AI chatbot API supporting OpenAI, Anthropic Claude, and Google Gemini",
    version="1.0.0"
)

templates = Jinja2Templates(directory="app/templates")

app.include_router(chat_router, prefix="/api", tags=["Chat"])

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    """
    Serve the chat UI homepage.
    
    This endpoint renders the main chat interface using the index.html template.
    """
    provider = os.getenv("AI_PROVIDER", "openai").upper()
    model = os.getenv("AI_MODEL", "default")
    
    return templates.TemplateResponse(
        "index.html",
        {
            "request": request,
            "provider": provider,
            "model": model
        }
    )

@app.get("/health")
async def health_check():
    """
    Health check endpoint.
    
    Returns:
        Status message indicating the API is running
    """
    return {
        "status": "healthy",
        "provider": os.getenv("AI_PROVIDER", "openai"),
        "model": os.getenv("AI_MODEL", "default")
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=5000)
