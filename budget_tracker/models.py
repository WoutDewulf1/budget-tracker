# -*- coding: utf-8 -*-
"""
Created on Thu Dec  3 12:02:42 2026

@author: woutd
"""

"""Data models and custom exceptions for the budget tracker."""
from dataclasses import dataclass


class CategoryNotFoundError(Exception):
    """Raised when a category id is not in the database."""


@dataclass
class Category:         # the folder. Created once.
    id: int
    name: str           # "Boodschappen" or "Studentenjob"
    kind: str           # "income" or "expense"


@dataclass
class Entry:            # the receipt you put inside that folder
    id: int
    category_id: int    # foreign key to Category.id
    day: str            # 2026-12-14
    amount: float       # 45.50
    description: str    # "Colruyt weekboodschappen" or "Loon november"