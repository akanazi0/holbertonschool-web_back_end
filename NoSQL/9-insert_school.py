#!/usr/bin/env python3
"""Define insert_school, which adds a school document to a collection."""


def insert_school(mongo_collection, **kwargs):
    """Insert a document built from kwargs and return its new _id."""
    new_school = mongo_collection.insert_one(kwargs)
    return new_school.inserted_id
