#!/usr/bin/env python3
"""
Deletion-resilient hypermedia pagination of a dataset.
"""
import csv
from typing import Dict, List


class Server:
    """Server class to paginate a database of popular baby names.
    """
    DATA_FILE = "Popular_Baby_Names.csv"

    def __init__(self) -> None:
        """Initialize the server with an empty dataset cache.
        """
        self.__dataset = None
        self.__indexed_dataset = None

    def dataset(self) -> List[List]:
        """Load the dataset from the CSV file once and cache it.
        """
        if self.__dataset is None:
            with open(self.DATA_FILE) as f:
                reader = csv.reader(f)
                dataset = [row for row in reader]
            self.__dataset = dataset[1:]

        return self.__dataset

    def indexed_dataset(self) -> Dict[int, List]:
        """Return the dataset indexed by sorting position, starting at 0.
        """
        if self.__indexed_dataset is None:
            dataset = self.dataset()
            self.__indexed_dataset = {
                i: dataset[i] for i in range(len(dataset))
            }
        return self.__indexed_dataset

    def get_hyper_index(self, index: int = None,
                        page_size: int = 10) -> Dict:
        """Return a page starting at index, skipping over deleted rows.
        """
        index = 0 if index is None else index
        assert type(index) is int and type(page_size) is int
        assert page_size > 0
        rows = self.indexed_dataset()
        last = max(rows, default=-1)
        assert 0 <= index <= last

        data = []
        current = index
        while current <= last and len(data) < page_size:
            if current in rows:
                data.append(rows[current])
            current += 1
        while current <= last and current not in rows:
            current += 1

        return {
            'index': index,
            'data': data,
            'page_size': len(data),
            'next_index': current if current <= last else None
        }
