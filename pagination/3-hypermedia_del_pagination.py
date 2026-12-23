#!/usr/bin/env python3
"""Paginate popular baby names by stable indexes that survive deletions."""

import csv
from typing import Dict, List, Optional, Union


class Server:
    """Server class to paginate a database of popular baby names."""

    DATA_FILE = "Popular_Baby_Names.csv"

    def __init__(self) -> None:
        """Initialize the caches for the CSV rows and their indexes."""
        self.__dataset: Optional[List[List[str]]] = None
        self.__indexed_dataset: Optional[Dict[int, List[str]]] = None

    def dataset(self) -> List[List[str]]:
        """Load the CSV without its header and cache the rows."""
        if self.__dataset is None:
            with open(self.DATA_FILE, encoding="utf-8", newline="") as f:
                reader = csv.reader(f)
                dataset = list(reader)
            self.__dataset = dataset[1:]

        return self.__dataset

    def indexed_dataset(self) -> Dict[int, List[str]]:
        """Cache each row under its original zero-based index."""
        if self.__indexed_dataset is None:
            self.__indexed_dataset = dict(enumerate(self.dataset()))

        return self.__indexed_dataset

    def get_hyper_index(
        self, index: Optional[int] = None, page_size: int = 10
    ) -> Dict[str, Union[int, List[List[str]], None]]:
        """Return a page of surviving rows and its next available index."""
        if index is None:
            index = 0
        assert type(page_size) is int and page_size > 0
        end = len(self.dataset())
        assert type(index) is int and 0 <= index < end

        indexed_dataset = self.indexed_dataset()
        rows = []
        next_index = None
        for cursor in range(index, end):
            row = indexed_dataset.get(cursor)
            if row is None:
                continue
            if len(rows) == page_size:
                next_index = cursor
                break
            rows.append(row)

        return {
            'index': index,
            'data': rows,
            'page_size': len(rows),
            'next_index': next_index,
        }
