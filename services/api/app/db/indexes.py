from pymongo import ASCENDING, DESCENDING, IndexModel


INDEXES: dict[str, list[IndexModel]] = {
    "users": [
        IndexModel([("id", ASCENDING)], unique=True),
        IndexModel([("email", ASCENDING)], unique=True),
        IndexModel([("role", ASCENDING)])
    ],
    "students": [
        IndexModel([("id", ASCENDING)], unique=True),
        IndexModel([("user_id", ASCENDING)], unique=True),
        IndexModel([("branch", ASCENDING), ("batch", DESCENDING)]),
        IndexModel([("cgpa", DESCENDING)]),
        IndexModel([("skills", ASCENDING)])
    ],
    "recruiters": [
        IndexModel([("id", ASCENDING)], unique=True),
        IndexModel([("user_id", ASCENDING)], unique=True),
        IndexModel([("company_name", ASCENDING)])
    ],
    "jobs": [
        IndexModel([("id", ASCENDING)], unique=True),
        IndexModel([("recruiter_id", ASCENDING), ("status", ASCENDING)]),
        IndexModel([("required_skills", ASCENDING)]),
        IndexModel([("application_deadline", ASCENDING)])
    ],
    "applications": [
        IndexModel([("id", ASCENDING)], unique=True),
        IndexModel([("student_id", ASCENDING), ("job_id", ASCENDING)], unique=True),
        IndexModel([("job_id", ASCENDING), ("status", ASCENDING)]),
        IndexModel([("match_score", DESCENDING)])
    ],
    "interviews": [
        IndexModel([("id", ASCENDING)], unique=True),
        IndexModel([("application_id", ASCENDING)], unique=True),
        IndexModel([("scheduled_at", ASCENDING)])
    ],
    "placement_results": [
        IndexModel([("id", ASCENDING)], unique=True),
        IndexModel([("student_id", ASCENDING), ("result_status", ASCENDING)]),
        IndexModel([("job_id", ASCENDING)])
    ],
    "placement_drives": [
        IndexModel([("id", ASCENDING)], unique=True),
        IndexModel([("officer_id", ASCENDING), ("status", ASCENDING)]),
        IndexModel([("last_date", ASCENDING)])
    ],
    "notifications": [
        IndexModel([("id", ASCENDING)], unique=True),
        IndexModel([("user_id", ASCENDING), ("is_read", ASCENDING)]),
        IndexModel([("created_at", DESCENDING)])
    ]
}


async def ensure_indexes(database) -> None:
    for collection_name, indexes in INDEXES.items():
        await database[collection_name].create_indexes(indexes)

