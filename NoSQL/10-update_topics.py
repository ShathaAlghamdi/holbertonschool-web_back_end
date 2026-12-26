#!/usr/bin/env python3
"""Update the topics of a school in a MongoDB collection."""


def update_topics(mongo_collection, name, topics):
    """Set topics (list of strings) on every school called name."""
    mongo_collection.update_many(
        {"name": name},
        {"$set": {"topics": topics}}
    )
