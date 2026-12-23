#!/usr/bin/env python3
"""Paginate popular baby names and provide page navigation metadata."""

import csv
from typing import Dict, List, Optional, Union


def index_range(page: int, page_size: int) -> tuple[int, int]:
    """Return the start and exclusive end indexes for a one-based page."""
    start = (page - 1) * page_size
    end = start + page_size
    return start, end


class Server:
    """Server class to paginate a database of popular baby names."""

    DATA_FILE = "Popular_Baby_Names.csv"

    def __init__(self) -> None:
        """Initialize an empty cache for the CSV rows."""
        self.__dataset: Optional[List[List[str]]] = None

    def dataset(self) -> List[List[str]]:
        """Load the CSV without its header and cache the rows."""
        if self.__dataset is None:
            with open(self.DATA_FILE, encoding="utf-8", newline="") as f:
                reader = csv.reader(f)
                dataset = list(reader)
            self.__dataset = dataset[1:]

        return self.__dataset

    def get_page(self, page: int = 1, page_size: int = 10) -> List[List[str]]:
        """Return the rows in a one-based page of the dataset."""
        assert type(page) is int and page > 0
        assert type(page_size) is int and page_size > 0
        start, end = index_range(page, page_size)
        return self.dataset()[start:end]

    def get_hyper(
        self, page: int = 1, page_size: int = 10
    ) -> Dict[str, Union[int, List[List[str]], None]]:
        """Return one page of rows with its navigation metadata."""
        rows = self.get_page(page, page_size)
        total_pages = (len(self.dataset()) + page_size - 1) // page_size
        return {
            'page_size': len(rows),
            'page': page,
            'data': rows,
            'next_page': page + 1 if page < total_pages else None,
            'prev_page': page - 1 if page > 1 else None,
            'total_pages': total_pages,
        }
