import PyPDF2


def extract_text_from_pdf(pdf_file):
    """
    Extract text from uploaded PDF resume.
    """

    text = ""

    try:
        pdf_reader = PyPDF2.PdfReader(pdf_file)

        for page in pdf_reader.pages:
            page_text = page.extract_text()

            if page_text:
                text += page_text + "\n"

        return text

    except Exception as e:
        return f"Error reading PDF: {str(e)}"


def extract_resume_sections(resume_text):
    """
    Extract basic sections from resume.
    """

    sections = {
        "skills": "",
        "education": "",
        "projects": "",
        "experience": ""
    }

    lower_text = resume_text.lower()

    if "skills" in lower_text:
        sections["skills"] = "Skills section found"

    if "education" in lower_text:
        sections["education"] = "Education section found"

    if "project" in lower_text:
        sections["projects"] = "Projects section found"

    if "experience" in lower_text:
        sections["experience"] = "Experience section found"

    return sections


def calculate_resume_score(resume_text):
    """
    Simple Resume Score out of 100
    """

    score = 0

    keywords = [
        "python",
        "java",
        "sql",
        "power bi",
        "machine learning",
        "data analytics",
        "github",
        "project",
        "internship",
        "communication"
    ]

    resume_text = resume_text.lower()

    for keyword in keywords:
        if keyword in resume_text:
            score += 10

    return min(score, 100)