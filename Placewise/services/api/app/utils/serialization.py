from datetime import datetime


def serialize_mongo(payload):
    if isinstance(payload, list):
        return [serialize_mongo(item) for item in payload]
    if isinstance(payload, dict):
        return {
            key: serialize_mongo(value)
            for key, value in payload.items()
            if key != "_id"
        }
    if isinstance(payload, datetime):
        return payload
    return payload

