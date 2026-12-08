# -*- coding: utf-8 -*-
"""
Created on Thu Dec  3 12:02:42 2026

@author: woutd
"""

"""Data models and custom exceptions for the reading log."""
from dataclasses import dataclass


class BookNotFoundError(Exception):
    """Raised when a book id is not in the database."""


@dataclass
class Book:
    id: int
    title: str
    author: str
    pages: int