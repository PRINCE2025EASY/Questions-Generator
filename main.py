"""
main.py
-------
Question Generator - FastAPI backend.

Routes:
    GET  /          -> serves the homepage (the input form)
    POST /generate  -> receives Subject / Topic / Number of Questions,
                        asks the Core Generation Engine for questions,
                        and returns the page with the results injected.

Author: Prince Pio Anaayire
"""

from pathlib import Path

from fastapi import FastAPI, Form
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles

from question_engine import generate_questions

app = FastAPI(title="Question Generator")

BASE_DIR = Path(__file__).resolve().parent
STATIC_DIR = BASE_DIR / "static"

# Serve everything in /static (style.css, etc.) at /static/...
app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")


def build_page(results_html: str = "") -> str:
    """
    Load the base index.html template and swap the
    <!-- RESULTS_PLACEHOLDER --> comment for real results markup.

    Keeping this as its own function means both the homepage route and
    the generate route can reuse the exact same page shell.
    """
    template = (STATIC_DIR / "index.html").read_text(encoding="utf-8")
    return template.replace("<!-- RESULTS_PLACEHOLDER -->", results_html)


def render_questions(subject: str, topic: str, questions: list[str]) -> str:
    """Turn a list of question strings into the results HTML block."""
    items = "\n".join(f"<li>{q}</li>" for q in questions)
    return f"""
    <section class="results" id="results">
        <h2>Questions on <span class="highlight">{topic}</span>
            <span class="subject-tag">{subject}</span>
        </h2>
        <ol class="question-list">
            {items}
        </ol>
    </section>
    """


@app.get("/", response_class=HTMLResponse)
async def homepage():
    """Homepage: just the empty form, no results yet."""
    return build_page()


@app.post("/generate", response_class=HTMLResponse)
async def generate(
    subject: str = Form(...),
    topic: str = Form(...),
    num_questions: int = Form(5),
):
    """
    Handle the form submission:
    1. Send the user's request to the Core Generation Engine.
    2. Convert the response into a list of questions.
    3. Return the page with the results section filled in.
    """
    questions = generate_questions(subject, topic, num_questions)
    results_html = render_questions(subject, topic, questions)
    return build_page(results_html)
