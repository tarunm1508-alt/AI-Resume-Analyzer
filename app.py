import re

import streamlit as st
from docx import Document
from pypdf import PdfReader

st.set_page_config(page_title="AI Resume Analyzer", page_icon="📄", layout="wide")

SKILL_GROUPS = {
    "Programming": ["python", "java", "javascript", "typescript", "c++", "c", "sql"],
    "Web": ["html", "css", "react", "node.js", "express", "fastapi", "flask"],
    "Data & AI": ["machine learning", "deep learning", "pandas", "numpy", "scikit-learn", "tensorflow", "pytorch", "nlp", "rag"],
    "Databases & Tools": ["postgresql", "mysql", "mongodb", "firebase", "git", "github", "docker", "aws"],
    "Core CS": ["data structures", "algorithms", "operating systems", "dbms", "computer networks"],
}

def extract_text(uploaded_file):
    name = uploaded_file.name.lower()
    if name.endswith(".pdf"):
        reader = PdfReader(uploaded_file)
        return "\n".join(page.extract_text() or "" for page in reader.pages)
    if name.endswith(".docx"):
        doc = Document(uploaded_file)
        paragraph_text = [p.text for p in doc.paragraphs]
        table_text = [
            cell.text
            for table in doc.tables
            for row in table.rows
            for cell in row.cells
        ]
        return "\n".join(paragraph_text + table_text)
    raise ValueError("Please upload a PDF or DOCX file.")

def normalize(text):
    return re.sub(r"\s+", " ", text.lower()).strip()

def contains_term(text, term):
    pattern = r"(?<![a-z0-9])" + re.escape(term.lower()) + r"(?![a-z0-9])"
    return re.search(pattern, text) is not None

st.title("📄 AI Resume Analyzer")
st.caption("A transparent, local-first resume and job-description matching baseline.")

with st.sidebar:
    st.header("How it works")
    st.write("The app extracts text and checks relevant keywords. It does not make hiring decisions or verify claims.")
    st.info("Tip: use a text-based PDF or DOCX for the best extraction results.")

resume_file = st.file_uploader("Upload your resume", type=["pdf", "docx"])
job_description = st.text_area("Paste the job description", height=220, placeholder="Paste the internship or job description here...")

if st.button("Analyze resume", type="primary", disabled=not (resume_file and job_description.strip())):
    try:
        resume_text = extract_text(resume_file)
        if not resume_text.strip():
            st.error("No selectable text was found. This may be a scanned PDF; OCR is not included yet.")
            st.stop()

        resume_norm = normalize(resume_text)
        jd_norm = normalize(job_description)
        all_skills = [skill for group in SKILL_GROUPS.values() for skill in group]
        jd_skills = [s for s in all_skills if contains_term(jd_norm, s)]
        resume_skills = [s for s in all_skills if contains_term(resume_norm, s)]
        matched = [s for s in jd_skills if s in resume_skills]
        missing = [s for s in jd_skills if s not in resume_skills]
        score = round(100 * len(matched) / len(jd_skills)) if jd_skills else 0

        left, right = st.columns(2)
        left.metric("Keyword coverage", f"{score}%", help="Matched listed skills divided by listed skills found in the job description.")
        right.metric("Matched skills", f"{len(matched)} / {len(jd_skills)}")

        st.subheader("Skills found in both")
        st.write(", ".join(matched) if matched else "No matching skills from the built-in list were detected.")
        st.subheader("Job-description skills not detected")
        st.write(", ".join(missing) if missing else "No missing skills from the built-in list were detected.")
        st.subheader("Other detected skills in your resume")
        st.write(", ".join(resume_skills) if resume_skills else "No skills from the built-in list were detected.")

        st.subheader("Resume section check")
        checks = {
            "Education": r"education|academic|university|college",
            "Projects": r"projects?|academic projects?",
            "Experience / Internship": r"experience|internship|employment",
            "Skills": r"skills|technical skills",
            "Certifications": r"certifications?|courses|training",
        }
        for label, pattern in checks.items():
            st.write(("✅ " if re.search(pattern, resume_norm) else "⚪ ") + label)

        st.subheader("Suggestions")
        if missing:
            st.write("- If you genuinely have any of the missing skills, describe where and how you used them.")
        st.write("- Add measurable project outcomes only when you can support them.")
        st.write("- Keep headings clear and use consistent dates and formatting.")
        st.write("- Tailor the resume to the role without adding experience you do not have.")

        st.caption("This heuristic score is not an ATS score, hiring probability, or assessment of your overall ability.")
    except Exception as exc:
        st.error(f"Could not analyze this file: {exc}")
