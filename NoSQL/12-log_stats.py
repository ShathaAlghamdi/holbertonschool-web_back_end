#!/usr/bin/env python3
"""Display stats about Nginx logs stored in MongoDB."""
from pymongo import MongoClient

METHODS = ["GET", "POST", "PUT", "PATCH", "DELETE"]


def log_stats(mongo_collection):
    """Print the number of logs, per method and for status checks."""
    print("{} logs".format(mongo_collection.count_documents({})))
    print("Methods:")
    for method in METHODS:
        count = mongo_collection.count_documents({"method": method})
        print("\tmethod {}: {}".format(method, count))
    status = mongo_collection.count_documents(
        {"method": "GET", "path": "/status"}
    )
    print("{} status check".format(status))


if __name__ == "__main__":
    client = MongoClient("mongodb://127.0.0.1:27017")
    log_stats(client.logs.nginx)
