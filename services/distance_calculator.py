"""Distance calculator

"""

from models.corpus import Corpus
from typing import List
from math import sqrt

class Distance:

    """Calculates distance between two vectors

    Attributes:
        corpus (Corpus): An object of Corpus class containing category objects with ave vector for each category
        vector (List(float)): A vectorized article
    
    """

    def __init__(self, corpus: Corpus, vector : List[float]) -> None:
        self._corpus = corpus
        self._vector = vector
        

    def calculate(self):

        smallest_distance = float("inf")
        best_category = None

        for category in self._corpus.categories:

            total = 0

            for a, b in zip(category.average_vector, self._vector):
                difference = (a - b) ** 2
                total += difference

            distance = sqrt(total)

            if distance < smallest_distance:
                smallest_distance = distance
                best_category = category

        return best_category.id