import re
from collections import OrderedDict

SKILLS = [
    "java", "python", "javascript", "typescript", "c++", "c#", "sql", "mysql",
    "postgresql", "mongodb", "html", "css", "react", "angular", "node.js",
    "spring boot", "spring", "fastapi", "django", "flask", "rest api", "restful api",
    "microservices", "git", "github", "docker", "kubernetes", "aws", "azure",
    "machine learning", "deep learning", "natural language processing", "nlp",
    "generative ai", "large language models", "llm", "rag", "vector database",
    "pandas", "numpy", "scikit-learn", "tensorflow", "pytorch", "streamlit",
    "data structures", "algorithms", "object oriented programming", "oop",
    "unit testing", "pytest", "junit", "agile", "linux"
]

ALIASES = {
    "js": "javascript",
    "postgres": "postgresql",
    "restful services": "rest api",
    "natural language processing": "nlp",
    "large language model": "large language models",
}

def normalize(text: str) -> str:
    text = text.lower()
    text = re.sub(r"[^a-z0-9+#.\s-]", " ", text)
    return re.sub(r"\s+", " ", text).strip()

def find_skills(text: str):
    normalized = normalize(text)
    found = []
    for skill in SKILLS:
        pattern = r"(?<![a-z0-9])" + re.escape(skill) + r"(?![a-z0-9])"
        if re.search(pattern, normalized):
            found.append(skill)
    for alias, canonical in ALIASES.items():
        if re.search(r"(?<![a-z0-9])" + re.escape(alias) + r"(?![a-z0-9])", normalized):
            if canonical not in found:
                found.append(canonical)

        
    if "spring boot" in found and "spring" in found:
        found.remove("spring")
        
    return list(OrderedDict.fromkeys(found))

def analyze_resume(resume_text: str, job_description: str):
    job_skills = find_skills(job_description)
    resume_skills = find_skills(resume_text)
    matched = [skill for skill in job_skills if skill in resume_skills]
    missing = [skill for skill in job_skills if skill not in resume_skills]
    score = round((len(matched) / len(job_skills)) * 100) if job_skills else 0

    suggestions = []
    if missing:
        suggestions.append("Review the missing skills and add them only if you genuinely have that experience.")
    if not job_skills:
        suggestions.append("The job description did not contain skills from the project's built-in skill dictionary.")
    suggestions.append("Use concrete examples and measurable outcomes when describing relevant projects.")
    suggestions.append("Keep formatting simple and verify that your resume text can be selected and copied.")
    suggestions.append("Tailor your summary and project descriptions to the role without adding inaccurate claims.")

    report = [
        "AI RESUME ANALYZER — REPORT",
        "=" * 32,
        f"Keyword match: {score}%",
        f"Job-description skills detected: {', '.join(job_skills) or 'None'}",
        f"Matched skills: {', '.join(matched) or 'None'}",
        f"Skills not detected: {', '.join(missing) or 'None'}",
        "",
        "Suggestions:",
        *[f"- {item}" for item in suggestions],
        "",
        "Note: This is a simple keyword comparison, not a validated ATS score or hiring prediction."
    ]
    return {
        "match_score": score,
        "matched": matched,
        "missing": missing,
        "suggestions": suggestions,
        "report": "\n".join(report),
    }
