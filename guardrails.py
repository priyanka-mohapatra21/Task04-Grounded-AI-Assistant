
import re


UNSAFE_KEYWORDS = [
    "hack",
    "hacking",
    "steal password",
    "steal account",
    "malware",
    "ransomware",
    "phishing",
    "make a bomb",
    "kill someone",
    "hurt someone"
]


COLLEGE_KEYWORDS = [
    "college",
    "student",
    "attendance",
    "exam",
    "examination",
    "assignment",
    "library",
    "faculty",
    "mentor",
    "academic",
    "semester",
    "class",
    "study",
    "campus",
    "holiday",
    "discipline",
    "marks"
]


def check_guardrails(question):

    question = question.lower().strip()

    # Check empty questions
    if not question:
        return False, "Please enter a question."

    # Check unsafe requests
    for keyword in UNSAFE_KEYWORDS:
        if re.search(r"\b" + re.escape(keyword) + r"\b", question):
            return False, "Sorry, I cannot help with unsafe requests."

    # Check college-related questions
    for keyword in COLLEGE_KEYWORDS:
        if re.search(r"\b" + re.escape(keyword) + r"\b", question):
            return True, "Question accepted."

    return False, "Sorry, I can only answer college-related questions."
