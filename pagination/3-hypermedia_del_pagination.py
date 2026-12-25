#!/usr/bin/env python3
"""
Deletion-resilient hypermedia pagination
"""

import csv
import math
from typing import Dict, List, Optional


class Server:
    """Server class to paginate a database of popular baby names."""

    DATA_FILE = "Popular_Baby_Names.csv"

    def __init__(self) -> None:
        """Initialize the server with empty dataset caches."""
        self.__dataset = None
        self.__indexed_dataset = None

    def dataset(self) -> List[List]:
        """Load and cache the CSV rows after skipping the header."""
        if self.__dataset is None:
            with open(self.DATA_FILE) as f:
                reader = csv.reader(f)
                dataset = [row for row in reader]
            self.__dataset = dataset[1:]

        return self.__dataset

    def indexed_dataset(self) -> Dict[int, List]:
        """Cache the rows by their original zero-based indexes."""
        if self.__indexed_dataset is None:
            dataset = self.dataset()
            truncated_dataset = dataset[:1000]
            self.__indexed_dataset = {
                i: dataset[i] for i in range(len(dataset))
            }
        return self.__indexed_dataset

    def get_hyper_index(
        self, index: Optional[int] = None, page_size: int = 10
    ) -> Dict:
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
