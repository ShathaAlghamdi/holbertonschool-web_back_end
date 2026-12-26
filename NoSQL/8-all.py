#!/usr/bin/env python3
"""List all documents of a MongoDB collection."""


def list_all(mongo_collection):
    """Return the list of all documents in mongo_collection.

    An empty list is returned if the collection has no document.
    """
    return list(mongo_collection.find())
