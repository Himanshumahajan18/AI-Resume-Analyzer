# AI Resume Analyzer

A beginner-friendly portfolio project that compares a resume with a job description and produces a transparent keyword-match report.

## Features

- Upload resumes in PDF, DOCX or TXT format.
- Paste a job description.
- Detect technologies and skills from a built-in dictionary.
- Show matched skills, skills not detected and a simple match percentage.
- Generate a downloadable text report.
- Includes automated tests.

## Technology

- Python
- Streamlit
- pypdf
- python-docx
- pytest

## Run locally

1. Install Python 3.10 or newer.
2. Clone this repository or download the source.
3. Open a terminal in the project folder.
4. Create and activate a virtual environment:

   **Windows**
   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   ```

   **macOS/Linux**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

5. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

6. Start the app:

   ```bash
   streamlit run app.py
   ```

7. Open the local URL shown in the terminal (usually `http://localhost:8501`).

## Run tests

```bash
pytest -q
```

## Project structure

```text
ai-resume-analyzer/
├── app.py
├── analyzer.py
├── parser.py
├── requirements.txt
├── README.md
├── .gitignore
└── tests/
    └── test_analyzer.py
```

## How the matching works

The app extracts readable text from the uploaded file, detects skills from a small built-in dictionary, and compares the detected skills with those in the job description.

The match percentage is:

`matched job-description skills / detected job-description skills * 100`

This is a basic keyword overlap metric. It is **not** a real ATS score, a semantic understanding model, or a prediction of whether a recruiter will shortlist a candidate. The built-in skill dictionary can be extended.

## Responsible use

- Only add skills to your resume when they reflect your actual abilities.
- Resume text is processed locally by this app; this project does not intentionally upload it to a third-party AI service.
- Scanned/image-only PDFs may not yield extractable text. OCR is not included.

## Suggested improvements

1. Add a configurable skill dictionary.
2. Add semantic similarity using sentence embeddings.
3. Add OCR for scanned resumes.
4. Add a FastAPI backend and persistent analysis history.
5. Add sample test files with synthetic, non-personal data.

## License

This project is provided under the MIT License. See `LICENSE`.
