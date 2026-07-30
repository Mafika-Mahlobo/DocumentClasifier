"""Article object

This module implements  Article class for representing a single article in Corpus

"""

from models.category import Category
from typing import List, Optional

class Article:

    """
    Attributes:
        title (str): Text article title
        category (Category): Category object
        text (str): Text article body/content
        Vector (List(float)): Vector representation of article
    """

    def __init__(self, title : str, category : Category, text : str, vector : Optional[List[float]] = None) -> None:
        self.title = title
        self.category = category
        self.text = text
        self.vector = vector