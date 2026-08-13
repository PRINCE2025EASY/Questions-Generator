#  Question Generator

**Author:** Prince Pio Anaayire

A web app that turns any Subject + Topic into a ready-made set of study
questions, built with FastAPI and a chalkboard-themed frontend.

---

## Project Overview

Question Generator is an interactive web application built for the
Startocode "Build the Question Generator" challenge. A user types in a
**Subject** (e.g. Biology), a **Topic** (e.g. Photosynthesis), and a
**Number of Questions**, then clicks **Generate Questions**. The backend
takes that input, runs it through a Core Generation Engine, and returns a
neatly numbered list of tailored study questions rendered right back on
the page.

The interface is styled as a classroom chalkboard, with a wood picture frame,
a chalk-dust textured board, a hand-chalked title, and questions written
out like numbered chalk lines, to fit the "study/quiz" subject matter of
the app.

## Steps / Approach

The project follows the step-by-step build plan supplied with the
challenge:

1. **Project setup**: created a `question-generator` project with a
   `static/` folder for the frontend.
2. **HTML page**: built `static/index.html`, the face of the app.
3. **Form**: added a `<form method="post" action="/generate">` with
   inputs for Subject, Topic, and Number of Questions, plus a
   "Generate Questions" button and a footer.
4. **CSS styling**: linked `static/style.css` and designed a distinct
   chalkboard visual identity (see Design notes below).
5. **FastAPI app**: created `main.py` and initialized `app = FastAPI()`.
6. **Static files**: mounted `static/` with `StaticFiles` so FastAPI can
   serve the HTML/CSS.
7. **`build_page()`**: a helper function that loads `index.html` and
   swaps an `<!-- RESULTS_PLACEHOLDER -->` comment for the real results
   markup, so both routes can reuse one page shell.
8. **Routes**: `GET /` serves the homepage; `POST /generate` handles the
   submitted form.
9. **Core Generation Engine**: `question_engine.py` is the "brain" that
   turns a Subject/Topic pair into a unique set of questions by combining
   them with a bank of proven question templates/stems (What is..., Why
   is... important, Compare and contrast..., etc.), so it can produce
   varied, non-repetitive questions without needing an external service.
10. **Process the response**: the engine returns a plain Python list of
    question strings.
11. **Display results**: `render_questions()` turns that list into an
    HTML block, which `build_page()` injects into the page, and the route
    returns it as an `HTMLResponse`.

### Design notes
The frontend follows a "chalkboard" concept: a wood-grain frame around a
textured blackboard, a hand-chalked display font (`Permanent Marker`) for
headings, a clean sans (`Work Sans`) for body copy, and a monospace font
(`JetBrains Mono`) for labels/tags, with alternating chalk-colored
numbers (yellow/pink/blue) marking each generated question.

## Future Improvements

- Add a difficulty selector (easy / medium / hard) that changes which
  question templates are used.
- Let users export the generated questions as a PDF or plain text file.
- Add a "regenerate" button that swaps in a fresh set of questions
  without re-typing the subject/topic.
- Support multiple question types (multiple-choice, true/false) instead
  of open-ended questions only.
- Swap in a live external question-generation API as an optional backend,
  falling back to the built-in engine if no API key is configured.

---

## Quick Start

1. **Open your terminal** and enter the `question-generator` folder.
2. **Create and activate a virtual environment** (recommended):
   ```bash
   python -m venv .venv
   source .venv/bin/activate   # Windows: .venv\Scripts\activate
   ```
3. **Install the dependencies** (only the first time):
   ```bash
   pip install fastapi uvicorn python-multipart
   ```
4. **Launch the app**:
   ```bash
   uvicorn main:app --reload --port 3003
   ```
5. **Open your browser** and go to: `http://localhost:3003`

## How to Play

1. **Subject**: Type something like "Science" or "History".
2. **Topic**: Type something specific like "Space" or "Dinosaurs".
3. **Count**: Pick how many questions you want (1-25).
4. **Click "Generate Questions"** and watch the magic happen!

## What's inside?

```
question-generator/
├── main.py               # FastAPI app: routes + build_page()
├── question_engine.py    # The Core Generation Engine
├── static/
│   ├── index.html        # The face of the app
│   └── style.css         # Chalkboard theme
└── README.md
```

Built by **Prince Pio Anaayire**.
