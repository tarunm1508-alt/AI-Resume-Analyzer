# AI Resume Analyzer

A local-first resume analysis MVP that extracts text from PDF/DOCX resumes and compares it with a job description.

## Features
- Upload a PDF or DOCX resume.
- Paste a target job description.
- Identify skills and keywords found in the resume and missing from it.
- Show a transparent keyword-coverage score and section checklist.
- Provide improvement suggestions without rewriting or inventing experience.

## Tech stack
Python, Streamlit, pypdf, python-docx.

## Run locally
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

## Current scope and limitations
This is an explainable NLP/keyword-matching baseline, not a trained machine-learning model or an ATS certification tool. The score is a heuristic and must not be treated as a hiring prediction. Scanned PDFs may require OCR, which is not included. Uploaded files are processed in the running app and are not intentionally saved by this code.

## Roadmap
- Add OCR for scanned resumes.
- Add semantic similarity using sentence embeddings.
- Add exportable, user-approved feedback reports.
- Add tests for PDF/DOCX parsing and matching.

## Responsible use
Review all suggestions yourself. Do not add skills, qualifications, or achievements you do not genuinely have.
