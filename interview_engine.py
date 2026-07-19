import os
import json
import random
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

genai.configure(api_key=GEMINI_API_KEY)

model = genai.GenerativeModel("gemini-3.5-flash")



generation_config = {
    "temperature": 0.7,
    "top_p": 0.95,
    "max_output_tokens": 2048
}

model = genai.GenerativeModel(
    model_name="gemini-3.5-flash",
    generation_config=generation_config
)




# -------------------------------
# Generate Resume-Based Questions
# -------------------------------


import re

def generate_resume_questions(resume_text):

    prompt = f"""
Based on this resume:

{resume_text}

Generate exactly 10 interview questions.

Format:

QUESTION: ...
ANSWER: ...

QUESTION: ...
ANSWER: ...

Do not add introductions.
Do not add explanations.
Start directly with QUESTION:
"""

    try:

        response = model.generate_content(prompt)

        text = response.text

        pattern = r"QUESTION:(.*?)ANSWER:(.*?)(?=QUESTION:|$)"

        matches = re.findall(
            pattern,
            text,
            re.DOTALL
        )

        questions = []

        for q, a in matches:

            questions.append({
                "question": q.strip(),
                "answer": a.strip()
            })

        return questions

    except Exception as e:

        return []
# -------------------------------
# Generate HR Questions
# -------------------------------

def generate_hr_questions():

    hr_questions = [
        "Tell me about yourself.",
        "Why should we hire you?",
        "What are your strengths?",
        "What are your weaknesses?",
        "Where do you see yourself in 5 years?",
        "Why do you want to work with our company?",
        "Describe a challenge you faced and how you handled it.",
        "What motivates you?",
        "Tell me about a time you worked in a team.",
        "How do you handle pressure?"
    ]

    random.shuffle(hr_questions)

    return hr_questions[:5]


# -------------------------------
# Generate Technical Questions
# -------------------------------

def generate_technical_questions(skill):

    prompt = f"""
    Generate 10 interview questions on {skill}.

    For each question provide:

    Question:
    Ideal Answer:
    Key Points:

    Format:

    Question 1:
    ...

    Ideal Answer:
    ...

    Key Points:
    - point 1
    - point 2
    - point 3
    """

    try:
        response = model.generate_content(prompt)
        return response.text

    except Exception as e:
        return f"Error: {str(e)}"

    prompt = f"""
    Generate 10 interview questions on {skill}.

    Mix:
    - Beginner
    - Intermediate
    - Advanced

    Return only questions.
    """

    try:
        response = model.generate_content(prompt)
        return response.text

    except Exception as e:
        return f"Error: {str(e)}"

    prompt = f"""
    Generate 10 interview questions on:

    {skill}

    Mix:
    - Beginner
    - Intermediate
    - Advanced

    Return only questions.
    """

    response = model.generate_content(prompt)

    return response.text


# -------------------------------
# Project-Based Questions
# -------------------------------

def generate_project_questions(project_name):

    prompt = f"""
    Generate 10 interview questions for the project:

    {project_name}

    Include:
    - Architecture
    - Database
    - APIs
    - Challenges
    - Deployment

    Return numbered questions.
    """

    response = model.generate_content(prompt)

    return response.text


# -------------------------------
# Company Specific Questions
# -------------------------------

def generate_company_questions(company_name):

    prompt = f"""
    Generate 10 interview questions that may be asked by:

    {company_name}

    Mix:
    - HR
    - Technical
    - Behavioral

    Return numbered questions.
    """

    response = model.generate_content(prompt)

    return response.text


# -------------------------------
# Single Question Generator
# -------------------------------

def generate_next_question(
        resume_text,
        interview_type="technical"
):

    prompt = f"""
    Resume:
    {resume_text}

    Interview Type:
    {interview_type}

    Generate ONE interview question only.
    """

    response = model.generate_content(prompt)

    return response.text.strip()


# -------------------------------
# Question Difficulty
# -------------------------------

def generate_question_by_level(
        topic,
        level="Beginner"
):

    prompt = f"""
    Generate one {level} level interview
    question on {topic}.

    Return only question.
    """

    response = model.generate_content(prompt)

    return response.text.strip()


# -------------------------------
# Mock Interview Session Class
# -------------------------------

class InterviewSession:

    def __init__(self):

        self.questions = []
        self.answers = []
        self.current_question = 0
        self.score = 0

    def add_question(self, question):

        self.questions.append(question)

    def add_answer(self, answer):

        self.answers.append(answer)

    def get_current_question(self):

        if self.current_question < len(self.questions):
            return self.questions[self.current_question]

        return None

    def next_question(self):

        self.current_question += 1

    def total_questions(self):

        return len(self.questions)

    def completed_questions(self):

        return len(self.answers)

    def progress(self):

        if len(self.questions) == 0:
            return 0

        return round(
            (len(self.answers) /
             len(self.questions)) * 100,
            2
        )


# -------------------------------
# Build Complete Interview
# -------------------------------

def create_interview_set(resume_text):

    prompt = f"""
    Analyze this resume:

    {resume_text}

    Create:

    5 Technical Questions
    3 Project Questions
    2 HR Questions

    Return JSON format:

    {{
      "technical":[...],
      "project":[...],
      "hr":[...]
    }}
    """

    try:

        response = model.generate_content(prompt)

        cleaned = response.text.replace(
            "```json",
            ""
        ).replace(
            "```",
            ""
        )

        return json.loads(cleaned)

    except Exception:

        return {
            "technical": [],
            "project": [],
            "hr": []
        }