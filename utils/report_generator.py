from fpdf import FPDF


def generate_report(ats_score, matched_skills, missing_skills, llm_analysis):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_auto_page_break(auto=True, margin=15)

    # Title
    pdf.set_font("Arial", "B", 18)
    pdf.cell(200, 12, "AI Resume Analysis Report", ln=True, align="C")

    pdf.ln(10)

    # ATS Score
    pdf.set_font("Arial", "B", 14)
    pdf.cell(200, 10, f"ATS Score: {ats_score:.2f}%", ln=True)

    pdf.ln(5)

    # Matched Skills
    pdf.set_font("Arial", "B", 13)
    pdf.cell(200, 10, "Matched Skills", ln=True)

    pdf.set_font("Arial", "", 12)
    for skill in matched_skills:
        pdf.cell(200, 8, f"- {skill}", ln=True)

    pdf.ln(5)

    # Missing Skills
    pdf.set_font("Arial", "B", 13)
    pdf.cell(200, 10, "Missing Skills", ln=True)

    pdf.set_font("Arial", "", 12)
    for skill in missing_skills:
        pdf.cell(200, 8, f"- {skill}", ln=True)

    pdf.ln(5)

    # AI Analysis
    pdf.set_font("Arial", "B", 13)
    pdf.cell(200, 10, "AI Analysis", ln=True)

    pdf.set_font("Arial", "", 11)

    clean_text = llm_analysis.replace("**", "")
    safe_text = clean_text.encode("latin-1", "ignore").decode("latin-1")

    pdf.multi_cell(0, 8, safe_text)

    file_name = "resume_analysis_report.pdf"
    pdf.output(file_name)

    return file_name