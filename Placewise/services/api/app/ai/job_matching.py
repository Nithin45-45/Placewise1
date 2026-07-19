import math
import re
from collections import Counter


def _tokenize(text: str) -> list[str]:
    return re.findall(r"[a-zA-Z][a-zA-Z\+\#\.]{1,}", text.lower())


def cosine_similarity(left: list[str], right: list[str]) -> float:
    if not left or not right:
        return 0.0

    left_counts = Counter(left)
    right_counts = Counter(right)
    vocabulary = set(left_counts) | set(right_counts)
    numerator = sum(left_counts[token] * right_counts[token] for token in vocabulary)
    left_norm = math.sqrt(sum(value * value for value in left_counts.values()))
    right_norm = math.sqrt(sum(value * value for value in right_counts.values()))
    if left_norm == 0 or right_norm == 0:
        return 0.0
    return numerator / (left_norm * right_norm)


def compute_job_match(student_skills: list[str], project_text: str, job_description: str, required_skills: list[str]) -> float:
    skill_overlap = cosine_similarity(student_skills, required_skills)
    context_overlap = cosine_similarity(_tokenize(project_text), _tokenize(job_description))
    weighted_score = (skill_overlap * 0.7) + (context_overlap * 0.3)
    return round(weighted_score * 100, 2)


def compute_ats_score(resume_keywords: list[str], job_description: str) -> tuple[float, list[str]]:
    job_tokens = set(_tokenize(job_description))
    matched = [keyword for keyword in resume_keywords if keyword in job_tokens]
    missing = sorted(token for token in list(job_tokens)[:25] if token not in matched)
    score = (len(matched) / max(len(job_tokens), 1)) * 100
    return round(min(score * 4, 100), 2), missing[:8]

