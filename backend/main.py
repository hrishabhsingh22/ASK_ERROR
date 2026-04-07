from fastapi import FastAPI

from backend.models import ErrorRequest

from backend.prompts import error_prompt

from backend.openai_service import analyze_error_with_ai


app = FastAPI(

title="AI Error Explainer API",

description="AI powered system to analyze programming errors",

version="1.0"

)


@app.get("/")

def home():

    return {

        "message":"AI Error Explainer Running"

    }


@app.post("/analyze-error")

def analyze_error(data:ErrorRequest):

    prompt = error_prompt(data.error)

    answer = analyze_error_with_ai(prompt)

    return {

        "error":data.error,

        "analysis":answer

    }


@app.post("/explain-simple")

def explain_simple(data:ErrorRequest):

    prompt = f"""

Explain this programming error in very simple beginner friendly language:

Error:
{data.error}

"""

    answer = analyze_error_with_ai(prompt)

    return {

        "simple_explanation":answer

    }