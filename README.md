# Question Generator
Author: Prince Pio Anaayire

Question Generator is an interactive web application. "Build the Question Generator" challenge. A user types in a
Subject (e.g. Biology), a Topic (e.g. Photosynthesis), and a
Number of Questions, then clicks Generate Questions.

# Project Overview
Question Generator is web app built with FastAPI
(Python) on the backend and plain HTML/CSS on the frontend. A user
types in a Subject (e.g. "Biology"), a Topic (e.g. "Photosynthesis"),
and a Number of Questions, then clicks Generate Questions. The backend takes that input, runs it through a Core Generation Engine, and returns a neatly numbered list of tailored study questions rendered right back on
the page.

# Steps / Approach
The project was built following these steps:
Create the project: set up the `question-generator` folder as the
workspace.

Build the HTML page: created `static/index.html`, the face of the
app.

Create the form: added inputs for Subject, Topic, and Number of
Questions, with the form's `method` set to `post` and `action` set to
`/generate`.

Style with CSS: linked `static/style.css` for a clean, card-based
"chalkboard and index card" look.

Create the FastAPI app: initialized `main.py` with
`app = FastAPI()`.

Connect static files: mounted `static/` with `StaticFiles` so
FastAPI can serve the HTML/CSS.

Build the `build_page()` function: loads `index.html` and swaps a
placeholder comment for real, generated results.

Create the routes: `@app.get("/")` for the homepage and
`@app.post("/generate")` for the form submission.

Send the request to the Core Engine: `requests.post()` sends the
subject, topic, and count to the external question-generation service
(with a local fallback if that's not configured).

Process the response: the JSON reply is converted into a plain
Python list of question strings.

Display the results: the updated page (form + results) is
returned as an `HTMLResponse`.

# Future Improvements
Add support for different question types (multiple choice, true/false,
fill-in-the-blank) instead of only open-ended questions.
Let users download or export their generated question set as a PDF or
text file.
Add a loading indicator while questions are being generated, and
friendlier error messages if the Core Engine is unreachable.
Save a history of previously generated question sets per user/session.
Add automated tests for the `/generate` route and the question
generation logic.
Add difficulty levels (easy / medium / hard) as an extra form field.

Built by Prince Pio Anaayire, using Startocode's project guide.