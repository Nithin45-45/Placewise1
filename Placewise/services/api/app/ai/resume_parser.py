import io
import re
from collections import Counter

from PyPDF2 import PdfReader

SKILL_LEXICON = {
    "python",
    "java",
    "c++",
    "javascript",
    "typescript",
    "react",
    "next.js",
    "node.js",
    "fastapi",
    "django",
    "mongodb",
    "mysql",
    "postgresql",
    "sql",
    "machine learning",
    "nlp",
    "data structures",
    "algorithms",
    "docker",
    "aws",
    "git",
    "tailwind",
    "rest api",
    "system design"
}


def extract_text_from_pdf_bytes(file_bytes: bytes) -> str:
    reader = PdfReader(io.BytesIO(file_bytes))
    pages = [page.extract_text() or "" for page in reader.pages]
    return "\n".join(pages)


def normalize_text(text: str) -> str:
    return re.sub(r"\s+", " ", text.lower()).strip()


def extract_skills(text: str) -> list[str]:
    lowered = normalize_text(text)
    discovered = [skill for skill in SKILL_LEXICON if skill in lowered]
    return sorted(discovered)


def extract_keywords(text: str, top_n: int = 15) -> list[str]:
    tokens = re.findall(r"[a-zA-Z][a-zA-Z\+\#\.]{2,}", normalize_text(text))
    frequencies = Counter(token for token in tokens if token not in {"with", "from", "that", "have", "using"})
    return [token for token, _ in frequencies.most_common(top_n)]


def parse_resume_text(text: str) -> dict:
    email_match = re.search(r"[\w\.-]+@[\w\.-]+\.\w+", text)
    phone_match = re.search(r"(\+?\d[\d\-\s]{8,}\d)", text)
    skills = extract_skills(text)
    keywords = extract_keywords(text)
    return {
        "email": email_match.group(0) if email_match else None,
        "phone": phone_match.group(0) if phone_match else None,
        "skills": skills,
        "keywords": keywords,
        "summary": f"Detected {len(skills)} core skills and {len(keywords)} recurring resume keywords."
    }

