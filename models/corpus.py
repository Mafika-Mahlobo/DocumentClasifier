"""Corpus test data model for a document classifier.

This module provides the Corpus class for representing a small
collection of sample documents.

"""

from typing import List
from models.article import Article
from models.category import Category
from models.concept_list import ConceptList


class Corpus:
    """Test dataset holder for a document classifier.

    Attributes:
        article (list[Article]): Sample text documents to classify.
        category (List(Category)): integer representing document category
        concepts (ConceptList): list of concepts
    """

    def __init__(self, articles : List[Article], categories: List[Category], concepts : ConceptList) -> None:
        self.articles = articles
        self.categories = categories
        self.concepts = concepts

    

    
