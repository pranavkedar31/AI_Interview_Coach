from fpdf import FPDF
import os
from datetime import datetime


class InterviewReportPDF(FPDF):

    def header(self):
        self.set_font("Helvetica", "B", 16)
        self.cell(
            0,
            10,
            "AI Interview Coach Report",
            ln=True,
            align="C"
        )
        self.ln(5)

    def footer(self):
        self.set_y(-15)

        self.set_font(
            "Helvetica",
            "I",
            8
        )

        self.cell(
            0,
            10,
            f"Page {self.page_no()}",
            align="C"
        )


def generate_pdf_report(
        candidate_name,
        technical_score,
        communication_score,
        confidence_score,
        overall_score,
        strengths,
        weaknesses,
        final_feedback
):

    os.makedirs(
        "reports",
        exist_ok=True
    )

    pdf = InterviewReportPDF()

    pdf.add_page()

    pdf.set_font(
        "Helvetica",
        "",
        12
    )

    pdf.cell(
        0,
        10,
        f"Candidate Name: {candidate_name}",
        ln=True
    )

    pdf.cell(
        0,
        10,
        f"Generated On: {datetime.now()}",
        ln=True
    )

    pdf.ln(5)

    # Scores Section

    pdf.set_font(
        "Helvetica",
        "B",
        14
    )

    pdf.cell(
        0,
        10,
        "Interview Scores",
        ln=True
    )

    pdf.set_font(
        "Helvetica",
        "",
        12
    )

    pdf.cell(
        0,
        10,
        f"Technical Score: {technical_score}/100",
        ln=True
    )

    pdf.cell(
        0,
        10,
        f"Communication Score: {communication_score}/100",
        ln=True
    )

    pdf.cell(
        0,
        10,
        f"Confidence Score: {confidence_score}/100",
        ln=True
    )

    pdf.cell(
        0,
        10,
        f"Overall Score: {overall_score}/100",
        ln=True
    )

    pdf.ln(5)

    # Strengths

    pdf.set_font(
        "Helvetica",
        "B",
        14
    )

    pdf.cell(
        0,
        10,
        "Strengths",
        ln=True
    )

    pdf.set_font(
        "Helvetica",
        "",
        11
    )

    pdf.multi_cell(
        0,
        8,
        strengths
    )

    pdf.ln(3)

    # Weaknesses

    pdf.set_font(
        "Helvetica",
        "B",
        14
    )

    pdf.cell(
        0,
        10,
        "Weaknesses",
        ln=True
    )

    pdf.set_font(
        "Helvetica",
        "",
        11
    )

    pdf.multi_cell(
        0,
        8,
        weaknesses
    )

    pdf.ln(3)

    # Final Feedback

    pdf.set_font(
        "Helvetica",
        "B",
        14
    )

    pdf.cell(
        0,
        10,
        "Final Interview Feedback",
        ln=True
    )

    pdf.set_font(
        "Helvetica",
        "",
        11
    )

    pdf.multi_cell(
        0,
        8,
        final_feedback
    )

    filename = (
        f"reports/"
        f"{candidate_name.replace(' ', '_')}_report.pdf"
    )

    pdf.output(filename)

    return filename