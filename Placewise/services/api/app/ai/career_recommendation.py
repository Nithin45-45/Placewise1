ROLE_SKILL_MAP = {
    "backend engineer": ["python", "fastapi", "sql", "mongodb", "system design", "docker"],
    "frontend engineer": ["javascript", "typescript", "react", "next.js", "tailwind", "ui"],
    "data analyst": ["python", "sql", "statistics", "excel", "power bi", "machine learning"],
    "ml engineer": ["python", "machine learning", "nlp", "data structures", "docker", "aws"]
}

COURSE_LIBRARY = {
    "python": "Python backend mastery track",
    "fastapi": "FastAPI services and API design",
    "sql": "Advanced SQL and query optimization",
    "mongodb": "MongoDB data modeling for production apps",
    "system design": "Scalable system design for interviews",
    "react": "Modern React and state architecture",
    "next.js": "Next.js full-stack app development",
    "machine learning": "Applied machine learning foundation lab",
    "nlp": "Natural language processing mini specialization",
    "docker": "Containers for full-stack deployment"
}


def recommend_skill_gaps(student_skills: list[str], target_roles: list[str]) -> list[dict]:
    normalized_skills = {skill.lower() for skill in student_skills}
    gaps: list[dict] = []

    for role in target_roles or ["backend engineer"]:
        expected_skills = ROLE_SKILL_MAP.get(role.lower(), [])
        for skill in expected_skills:
            if skill not in normalized_skills:
                gaps.append(
                    {
                        "role": role,
                        "skill": skill,
                        "course": COURSE_LIBRARY.get(skill, f"Recommended guided module for {skill.title()}")
                    }
                )

    unique: dict[str, dict] = {}
    for gap in gaps:
        unique[gap["skill"]] = gap
    return list(unique.values())[:6]

