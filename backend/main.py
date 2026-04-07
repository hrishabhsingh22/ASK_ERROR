from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from backend.models import ErrorRequest
from backend.prompts import error_prompt
from backend.openai_service import analyze_error_with_ai


# Create FastAPI app
app = FastAPI(
    title="AI Error Explainer API",
    description="API to analyze programming errors using AI",
    version="1.0"
)


# CORS middleware (VERY IMPORTANT FOR FRONTEND)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # Allow all origins for development
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Health check route
@app.get("/")
async def home():
    return {
        "message": "AI Error Explainer Running"
    }


# Main analysis endpoint
@app.post("/analyze-error")
async def analyze_error(data: ErrorRequest):

    try:

        prompt = error_prompt(data.error)

        answer = analyze_error_with_ai(prompt)

        return {
            "error": data.error,
            "analysis": answer
        }

    except Exception as e:

        return {
            "error": "Backend processing error",
            "details": str(e)
        }


# Simple explanation endpoint
@app.post("/explain-simple")
async def explain_simple(data: ErrorRequest):

    try:

        prompt = f"""
Explain this programming error in very simple beginner friendly language:

Error:
{data.error}
"""

        answer = analyze_error_with_ai(prompt)

        return {
            "simple_explanation": answer
        }

    except Exception as e:

        return {
            "error": "Backend processing error",
            "details": str(e)
        }