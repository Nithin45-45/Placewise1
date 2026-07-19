import math
from pathlib import Path

try:
    from joblib import load
except ImportError:  # pragma: no cover - optional during scaffolding
    load = None

MODEL_PATH = Path(__file__).resolve().parents[2] / "artifacts" / "placement_model.joblib"


def _predict_with_trained_model(features: list[float]) -> float | None:
    if load is None or not MODEL_PATH.exists():
        return None

    model = load(MODEL_PATH)
    probability = model.predict_proba([features])[0][1]
    return round(probability * 100, 2)


def predict_success_probability(
    cgpa: float,
    skills_count: int,
    projects_count: int,
    certifications_count: int,
    interview_score: float = 0.0,
    ats_score: float = 0.0
) -> float:
    trained_probability = _predict_with_trained_model(
        [cgpa, skills_count, projects_count, certifications_count, interview_score, ats_score]
    )
    if trained_probability is not None:
        return trained_probability

    normalized = (
        (cgpa / 10) * 0.35
        + min(skills_count / 12, 1) * 0.2
        + min(projects_count / 4, 1) * 0.15
        + min(certifications_count / 5, 1) * 0.1
        + min(interview_score / 100, 1) * 0.1
        + min(ats_score / 100, 1) * 0.1
    )
    logit = (normalized * 6) - 3
    probability = 1 / (1 + math.exp(-logit))
    return round(probability * 100, 2)

