"""Article vectorize

This module implements the Vectorize class to convert article into vectors

"""

from models.corpus import Corpus
from collections import Counter

class Vectorize:
    """Creates a vector representing the number of each concept occurrences
       in an article

       Attributes:
            corpus (Corpus): Corpus object containing articles, concepts, and categories
    
    """

    def __init__(self, corpus : Corpus) -> None:
        self._corpus = corpus


    def build_vectors(self):

        for i in range(len(self._corpus.articles)):
            words = self._corpus.articles[i].text.split()
            vector = [0 for _ in range(len(self._corpus.concepts))]

            word_count = Counter(words)

            for concept in self._corpus.concepts:
                count = word_count[concept.name]
                vector[concept.index] = count

            self._corpus.articles[i].vector = vector

        return self._corpus