#!/usr/bin/env python3
"""Print stats about the Nginx logs stored in the logs.nginx collection."""
from pymongo import MongoClient


def print_log_stats(nginx_collection):
    """Print the log count, the count of each method and the status checks."""
    print("{} logs".format(nginx_collection.count_documents({})))
    print("Methods:")
    methods = ["GET", "POST", "PUT", "PATCH", "DELETE"]
    for method in methods:
        count = nginx_collection.count_documents({"method": method})
        print("\tmethod {}: {}".format(method, count))
    status_checks = nginx_collection.count_documents(
        {"method": "GET", "path": "/status"}
    )
    print("{} status check".format(status_checks))


if __name__ == "__main__":
    client = MongoClient('mongodb://127.0.0.1:27017')
    print_log_stats(client.logs.nginx)
