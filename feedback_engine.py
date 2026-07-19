import os
import re
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

genai.configure(
    api_key=os.getenv("GEMINI_API_KEY")
)

generation_config = {
    "temperature": 0.4,
    "top_p": 0.95,
    "max_output_tokens": 2048
}

model = genai.GenerativeModel(
    model_name="gemini-3.5-flash",
    generation_config=generation_config
)


# ----------------------------
# Answer Evaluation
# ----------------------------

def evaluate_answer(question, answer):

    prompt = f"""
    You are a professional technical interviewer.

    Question:
    {question}

    Candidate Answer:
    {answer}

    Evaluate the answer and provide:

    Technical Score: /100
    Communication Score: /100
    Confidence Score: /100

    Strengths:
    - point 1
    - point 2

    Weaknesses:
    - point 1
    - point 2

    Improvement Suggestions:
    - point 1
    - point 2

    Overall Feedback:
    """

    try:
        response = model.generate_content(prompt)
        return response.text

    except Exception as e:
        return f"Error: {str(e)}"


# ----------------------------
# Extract Score From Feedback
# ----------------------------

def extract_score(feedback_text):

    scores = re.findall(r'(\d+)', feedback_text)

    if len(scores) >= 3:
        return {
            "technical": int(scores[0]),
            "communication": int(scores[1]),
            "confidence": int(scores[2])
        }

    return {
        "technical": 0,
        "communication": 0,
        "confidence": 0
    }


# ----------------------------
# Communication Score
# ----------------------------

def communication_score(answer):

    prompt = f"""
    Evaluate communication quality.

    Answer:
    {answer}

    Give score out of 100.

    Return only numeric score.
    """

    try:

        response = model.generate_content(prompt)

        score = re.findall(r'\d+', response.text)

        if score:
            return int(score[0])

        return 0

    except:
        return 0


# ----------------------------
# Technical Score
# ----------------------------

def technical_score(question, answer):

    prompt = f"""
    Question:
    {question}

    Answer:
    {answer}

    Evaluate technical correctness.

    Return score out of 100 only.
    """

    try:

        response = model.generate_content(prompt)

        score = re.findall(r'\d+', response.text)

        if score:
            return int(score[0])

        return 0

    except:
        return 0


# ----------------------------
# Confidence Score
# ----------------------------

def confidence_score(answer):

    prompt = f"""
    Evaluate confidence level in answer.

    Answer:
    {answer}

    Return score out of 100 only.
    """

    try:

        response = model.generate_content(prompt)

        score = re.findall(r'\d+', response.text)

        if score:
            return int(score[0])

        return 0

    except:
        return 0


# ----------------------------
# Strengths Analysis
# ----------------------------

def strengths_analysis(answer):

    prompt = f"""
    Analyze candidate answer.

    Answer:
    {answer}

    List top strengths.

    Return 5 bullet points.
    """

    try:

        response = model.generate_content(prompt)
        return response.text

    except Exception as e:
        return str(e)


# ----------------------------
# Weakness Analysis
# ----------------------------

def weakness_analysis(answer):

    prompt = f"""
    Analyze candidate answer.

    Answer:
    {answer}

    List weaknesses.

    Return 5 bullet points.
    """

    try:

        response = model.generate_content(prompt)
        return response.text

    except Exception as e:
        return str(e)


# ----------------------------
# Improvement Suggestions
# ----------------------------

def improvement_suggestions(answer):

    prompt = f"""
    Candidate Answer:
    {answer}

    Give detailed suggestions
    to improve interview performance.

    Return bullet points.
    """

    try:

        response = model.generate_content(prompt)
        return response.text

    except Exception as e:
        return str(e)


# ----------------------------
# Overall Interview Score
# ----------------------------

def calculate_overall_score(
        technical,
        communication,
        confidence
):

    return round(
        (
            technical +
            communication +
            confidence
        ) / 3,
        2
    )


# ----------------------------
# Generate Final Report
# ----------------------------

def generate_final_feedback(
        questions,
        answers
):

    interview_data = ""

    for q, a in zip(questions, answers):

        interview_data += f"""
        Question:
        {q}

        Answer:
        {a}

        """

    prompt = f"""
    Analyze complete interview.

    {interview_data}

    Generate:

    1. Overall Performance
    2. Technical Skills
    3. Communication Skills
    4. Confidence Level
    5. Strengths
    6. Weaknesses
    7. Improvement Plan
    8. Hiring Recommendation

    Return detailed report.
    """

    try:

        response = model.generate_content(prompt)

        return response.text

    except Exception as e:

        return str(e)