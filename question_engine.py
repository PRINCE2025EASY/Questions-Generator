
# Author: Prince Pio Anaayire

import random

# A bank of reusable question templates. {topic} and {subject} are filled
# in at generation time. Having a large bank means we can request many
# questions without obvious repetition.
QUESTION_TEMPLATES = [
    "What is {topic} in the context of {subject}?",
    "Why is {topic} an important concept in {subject}?",
    "Explain how {topic} works, using an example from {subject}.",
    "List three key facts every {subject} student should know about {topic}.",
    "How does {topic} relate to other concepts in {subject}?",
    "Describe a real-world application of {topic} within {subject}.",
    "Compare and contrast two different aspects of {topic}.",
    "What common misconceptions do students have about {topic} in {subject}?",
    "Define {topic} in your own words.",
    "What problem does {topic} help to solve in {subject}?",
    "Outline the main steps or stages involved in {topic}.",
    "What would happen if {topic} did not exist within {subject}?",
    "Give an example question that tests understanding of {topic}.",
    "How would you explain {topic} to someone new to {subject}?",
    "What are the advantages and limitations of {topic}?",
    "How has the understanding of {topic} changed over time in {subject}?",
    "What key terms are essential for understanding {topic}?",
    "How is {topic} assessed or measured in {subject}?",
    "What is the relationship between {topic} and everyday life?",
    "Predict a possible future development related to {topic} in {subject}.",
]


def generate_questions(subject: str, topic: str, count: int) -> list[str]:
    """
    Build a list of `count` unique questions tailored to the given
    subject and topic.

    Args:
        subject: e.g. "Science"
        topic: e.g. "Space"
        count: how many questions to generate (will be clamped to a
               sensible range).

    Returns:
        A list of question strings.
    """
    subject = (subject or "General Knowledge").strip() or "General Knowledge"
    topic = (topic or "the topic").strip() or "the topic"

    # Clamp count to a safe range so the UI can't be abused.
    count = max(1, min(int(count or 1), 25))

    templates = QUESTION_TEMPLATES.copy()
    random.shuffle(templates)

    # If more questions are requested than we have unique templates,
    # cycle back through a re-shuffled bank so questions still vary.
    questions = []
    while len(questions) < count:
        if not templates:
            templates = QUESTION_TEMPLATES.copy()
            random.shuffle(templates)
        template = templates.pop()
        questions.append(template.format(topic=topic, subject=subject))

    return questions
