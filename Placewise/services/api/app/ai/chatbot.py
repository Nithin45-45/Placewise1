from app.ai.knowledge_base import FAQS, SUGGESTIONS


def answer_query(question: str, context: dict | None = None) -> dict:
    lowered = question.lower()
    answer = "The placement assistant could not find a direct FAQ match, so it recommends checking your profile completeness and latest application status."

    for keyword, response in FAQS.items():
        if keyword in lowered:
            answer = response
            break

    if context and context.get("skills"):
        answer = f"{answer} Based on your profile, highlight {', '.join(context['skills'][:3])} in upcoming applications."

    return {"answer": answer, "suggestions": SUGGESTIONS}

