#!/usr/bin/env python3
"""Provide a helper for calculating pagination slice bounds."""


def index_range(page: int, page_size: int) -> tuple[int, int]:
    """Return the start and exclusive end indexes for a one-based page."""
    start = (page - 1) * page_size
    end = start + page_size
    return start, end
