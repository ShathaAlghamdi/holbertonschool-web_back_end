#!/usr/bin/env python3
"""
Simple helper function that computes pagination indexes.
"""
from typing import Tuple


def index_range(page: int, page_size: int) -> Tuple[int, int]:
    """Return the start and end indexes of the rows on a given page.
    """
    start = (page - 1) * page_size
    return (start, start + page_size)
