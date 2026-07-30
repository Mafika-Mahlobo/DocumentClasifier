"""Ordered collection of concepts

This module provides ConceptList class to store and order concept objects
"""

from typing import List
from models.concept import Concept

class ConceptList:

    """
    Attributes:
        concept (Concept): Concept object
    
    """

    def __init__(self) -> None:
        self._concepts = []


    @property
    def get_list(self) -> List:
        return self._concepts

    def add(self, concept : Concept) -> None:
        concept.index = len(self._concepts)
        self._concepts.append(concept)