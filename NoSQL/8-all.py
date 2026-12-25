#!/usr/bin/env python3
"""Define list_all, which returns every document of a collection."""


def list_all(mongo_collection):
    """Return a list of all documents in the collection, or an empty list."""
    return list(mongo_collection.find())
