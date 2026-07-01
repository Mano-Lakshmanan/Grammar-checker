from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.grammar import router as grammar_router

app = FastAPI(
    title="AI Grammar Checker API",
    description="Grammar Checker using FastAPI and Gemini API",
    version="1.0.0"
)

# CORS Configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],      # Change this to your frontend URL in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register API Routers
app.include_router(grammar_router)


@app.get("/")
async def root():
    return {
        "message": "AI Grammar Checker API is running successfully!"
    }


@app.get("/health")
async def health():
    return {
        "status": "healthy"
    }