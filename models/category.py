"""A single academic category

This module implement Category class to represent a single category object

"""

from typing import List, Optional

class Category:
    """
    Attributes:
        id (int): Integer representation of category
        average vector (List(float)): ...
    """

    def __init__(self, id : int, average_vector : Optional[List[float]] = None):
        self.id = id
        self.average_vector = average_vector