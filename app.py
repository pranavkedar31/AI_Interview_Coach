import streamlit as st
import pandas as pd

from resume_parser import (
    extract_text_from_pdf,
    calculate_resume_score
)

from interview_engine import (
    generate_resume_questions,
    generate_hr_questions
)

from feedback_engine import (
    evaluate_answer,
    extract_score,
    calculate_overall_score
)

from report_generator import (
    generate_pdf_report
)

# ----------------------------------
# Page Config
# ----------------------------------

st.set_page_config(
    page_title="AI Interview Coach",
    page_icon="🎯",
    layout="wide"
)

# ----------------------------------
# Session State
# ----------------------------------

if "questions" not in st.session_state:
    st.session_state.questions = []

if "answers" not in st.session_state:
    st.session_state.answers = []

if "feedbacks" not in st.session_state:
    st.session_state.feedbacks = []

# ----------------------------------
# Header
# ----------------------------------

st.title("🎯 AI Interview Preparation Platform")
st.markdown(
    "Upload your resume, generate interview questions, "
    "answer them, and receive AI-powered feedback."
)

# ----------------------------------
# Sidebar
# ----------------------------------

st.sidebar.header("Candidate Information")

candidate_name = st.sidebar.text_input(
    "Candidate Name",
    value="Candidate"
)

# ----------------------------------
# Resume Upload
# ----------------------------------

st.subheader("📄 Upload Resume")

uploaded_resume = st.file_uploader(
    "Upload PDF Resume",
    type=["pdf"]
)

resume_text = ""

if uploaded_resume:

    resume_text = extract_text_from_pdf(
        uploaded_resume
    )

    score = calculate_resume_score(
        resume_text
    )

    st.success("Resume Uploaded Successfully")

    st.metric(
        "Resume Score",
        f"{score}/100"
    )

    with st.expander("View Resume Text"):
        st.write(
            resume_text[:5000]
        )

# ----------------------------------
# Generate Questions
# ----------------------------------

st.subheader("🧠 Generate Questions")

col1, col2 = st.columns(2)

with col1:

    if st.button(
        "Generate Resume Questions"
    ):

        if resume_text:

            generated = generate_resume_questions(
            resume_text
            )

            st.session_state.questions = generated

            st.success(
                "Questions Generated"
            )

        else:

            st.warning(
                "Upload Resume First"
            )

with col2:

    if st.button(
        "Generate HR Questions"
    ):

        st.session_state.questions = (
            generate_hr_questions()
        )

# ----------------------------------
# Display Questions
# ----------------------------------

if st.session_state.questions:

    st.subheader("🎤 Mock Interview")

    for idx, item in enumerate(
            st.session_state.questions):

        # Resume question
        if isinstance(item, dict):

            question = item.get(
                "question",
                ""
            )

            ideal_answer = item.get(
                "answer",
                ""
            )

            st.markdown(
                f"### Question {idx+1}"
            )

            st.info(question)

            st.text_area(
                f"Your Answer {idx+1}",
                key=f"answer_{idx}",
                height=120
            )

            with st.expander(
                    "View Ideal Answer"):

                st.write(
                    ideal_answer
                )

        # HR Question
        else:

            st.markdown(
                f"### Question {idx+1}"
            )

            st.info(
                str(item)
            )

            st.text_area(
                f"Your Answer {idx+1}",
                key=f"answer_{idx}",
                height=120
            )
# ----------------------------------
# Evaluate Answers
# ----------------------------------

if st.button(
        "Evaluate Interview"
):

    total_technical = 0
    total_communication = 0
    total_confidence = 0

    strengths = []
    weaknesses = []

    st.session_state.feedbacks = []

    valid_answers = []

    valid_questions = []

    for idx, item in enumerate(
        st.session_state.questions):

        # Resume questions (dictionary)
        if isinstance(item, dict):
            question = item.get(
                "question",
                ""
            )

        # HR questions (string)
        else:
            question = str(item)

        if not question:
            continue

        answer = st.session_state.get(
            f"answer_{idx}",
            ""
        )

        if answer.strip():

            feedback = evaluate_answer(
                question,
                answer
            )

            st.session_state.feedbacks.append(
                feedback
            )

            scores = extract_score(
                feedback
            )

            total_technical += scores[
                "technical"
            ]

            total_communication += scores[
                "communication"
            ]

            total_confidence += scores[
                "confidence"
            ]

            valid_answers.append(
                answer
            )

            valid_questions.append(
                question
            )

    total_attempted = len(
        valid_answers
    )

    if total_attempted > 0:

        technical_avg = round(
            total_technical /
            total_attempted,
            2
        )

        communication_avg = round(
            total_communication /
            total_attempted,
            2
        )

        confidence_avg = round(
            total_confidence /
            total_attempted,
            2
        )

        overall_score = (
            calculate_overall_score(
                technical_avg,
                communication_avg,
                confidence_avg
            )
        )

        st.subheader(
            "📊 Interview Results"
        )

        c1, c2, c3, c4 = (
            st.columns(4)
        )

        c1.metric(
            "Technical",
            technical_avg
        )

        c2.metric(
            "Communication",
            communication_avg
        )

        c3.metric(
            "Confidence",
            confidence_avg
        )

        c4.metric(
            "Overall",
            overall_score
        )

        st.subheader(
            "📝 Detailed Feedback"
        )

        for i, fb in enumerate(
                st.session_state.feedbacks):

            with st.expander(
                    f"Question {i+1} Feedback"):

                st.write(fb)

        final_feedback = "\n\n".join(
            st.session_state.feedbacks
        )

        strengths_text = (
            "Good Communication Skills\n"
            "Technical Understanding\n"
            "Problem Solving Ability"
        )

        weaknesses_text = (
            "Need More Practice\n"
            "Improve Answer Depth"
        )

        pdf_path = (
            generate_pdf_report(
                candidate_name,
                technical_avg,
                communication_avg,
                confidence_avg,
                overall_score,
                strengths_text,
                weaknesses_text,
                final_feedback
            )
        )

        with open(
                pdf_path,
                "rb"
        ) as pdf_file:

            st.download_button(
                label="📥 Download PDF Report",
                data=pdf_file,
                file_name=pdf_path.split("/")[-1],
                mime="application/pdf"
            )

    else:

        st.warning(
            "Please answer at least one question."
        )

# ----------------------------------
# Footer
# ----------------------------------

st.markdown("---")
st.caption(
    "AI Interview Coach | Streamlit + Gemini"
)