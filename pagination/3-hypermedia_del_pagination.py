#!/usr/bin/env python3
"""
Deletion-resilient hypermedia pagination
"""

import csv
from typing import Dict, List, Optional, Union


class Server:
    """Server class to paginate a database of popular baby names."""

    DATA_FILE = "Popular_Baby_Names.csv"

    def __init__(self) -> None:
        """Initialize the server with empty dataset caches."""
        self.__dataset: Optional[List[List[str]]] = None
        self.__indexed_dataset: Optional[Dict[int, List[str]]] = None

    def dataset(self) -> List[List[str]]:
        """Load and cache the CSV rows after skipping the header."""
        if self.__dataset is None:
            with open(self.DATA_FILE, encoding="utf-8", newline="") as f:
                reader = csv.reader(f)
                dataset = list(reader)
            self.__dataset = dataset[1:]

        return self.__dataset

    def indexed_dataset(self) -> Dict[int, List[str]]:
        """Cache the rows by their original zero-based indexes."""
        if self.__indexed_dataset is None:
            self.__indexed_dataset = dict(enumerate(self.dataset()))
        return self.__indexed_dataset

    def get_hyper_index(
        self, index: Optional[int] = None, page_size: int = 10
    ) -> Dict[str, Union[int, List[List[str]], None]]:
        """Return a page starting at index, skipping any deleted rows."""
        if index is None:
            index = 0
        total = len(self.dataset())
        assert isinstance(index, int) and 0 <= index < total
        assert isinstance(page_size, int) and page_size > 0

        indexed = self.indexed_dataset()
        data = []
        current = index
        while len(data) < page_size and current < total:
            if current in indexed:
                data.append(indexed[current])
            current += 1

        while current < total and current not in indexed:
            current += 1

        return {
            "index": index,
            "data": data,
            "page_size": len(data),
            "next_index": current if current < total else None,
        }
