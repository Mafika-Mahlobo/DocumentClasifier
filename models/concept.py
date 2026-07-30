"""Concept class

This module provides the Concept class to represent a single concept

"""

class Concept:
    """Concept object class

    Attributes:
        name (str): Text representing a concept
        index (int): It's index in the concept list
    """

    def __init__(self, name: str, index: int = 0) -> None:
        self.name = name
        self.index = index