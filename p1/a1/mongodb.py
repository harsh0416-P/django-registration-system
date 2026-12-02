from functools import lru_cache

from django.conf import settings
from pymongo import MongoClient


@lru_cache(maxsize=1)
def _students_collection():
    client = MongoClient(
        settings.MONGODB_URI,
        serverSelectionTimeoutMS=settings.MONGODB_SERVER_SELECTION_TIMEOUT_MS,
    )
    return client[settings.MONGODB_DATABASE]['students']


def save_student(student):
    return _students_collection().insert_one(student)


def list_students():
    return list(
        _students_collection()
        .find({}, {'_id': 0})
        .sort('_id', 1)
    )
