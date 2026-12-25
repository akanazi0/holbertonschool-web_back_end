#!/usr/bin/env python3
"""Define schools_by_topic, which finds the schools that teach a topic."""


def schools_by_topic(mongo_collection, topic):
    """Return the list of school documents that have topic in their topics."""
    return list(mongo_collection.find({"topics": topic}))
