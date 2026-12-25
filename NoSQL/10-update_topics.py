#!/usr/bin/env python3
"""Define update_topics, which replaces the topics of a school."""


def update_topics(mongo_collection, name, topics):
    """Set the topics list of every school document with the given name."""
    mongo_collection.update_many({"name": name}, {"$set": {"topics": topics}})
