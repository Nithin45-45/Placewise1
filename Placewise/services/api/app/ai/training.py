from pathlib import Path

import pandas as pd
from joblib import dump
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split

FEATURE_COLUMNS = [
    "cgpa",
    "skills_count",
    "projects_count",
    "certifications_count",
    "interview_score",
    "ats_score"
]


def _synthetic_dataset() -> pd.DataFrame:
    rows = [
        [9.1, 9, 3, 2, 82, 88, 1],
        [8.7, 7, 2, 1, 75, 81, 1],
        [8.2, 6, 2, 1, 70, 74, 1],
        [7.9, 5, 2, 0, 64, 68, 1],
        [7.3, 4, 1, 0, 58, 61, 0],
        [6.8, 3, 1, 0, 49, 52, 0],
        [8.9, 8, 4, 3, 84, 91, 1],
        [7.1, 4, 1, 0, 55, 57, 0],
        [9.4, 10, 4, 3, 90, 95, 1],
        [6.5, 2, 0, 0, 42, 45, 0],
        [8.0, 6, 3, 1, 72, 78, 1],
        [7.4, 5, 1, 1, 60, 64, 0]
    ]
    columns = FEATURE_COLUMNS + ["placed"]
    return pd.DataFrame(rows, columns=columns)


def train_placement_model(csv_path: str | None = None, output_path: str = "artifacts/placement_model.joblib") -> Path:
    data = pd.read_csv(csv_path) if csv_path else _synthetic_dataset()
    train_frame, _ = train_test_split(data, test_size=0.2, random_state=42, stratify=data["placed"])

    model = RandomForestClassifier(n_estimators=150, random_state=42, class_weight="balanced")
    model.fit(train_frame[FEATURE_COLUMNS], train_frame["placed"])

    artifact_path = Path(output_path)
    artifact_path.parent.mkdir(parents=True, exist_ok=True)
    dump(model, artifact_path)
    return artifact_path


if __name__ == "__main__":
    path = train_placement_model()
    print(f"Model saved to {path}")
