"""Matrix builder

This module implements the Matrix service class to build a matrix of average average conceptual
content from each category.

"""

from models.corpus import Corpus

class Matrix:

    """Builds matrix (list of lists)
        Attributes:
            corpus (Corpus): Corpus object containing articles, concepts, and categories    
    """

    def __init__(self, corpus : Corpus) -> None:
        self._corpus = corpus
        self._matrix = []

    def matrix_build(self):

        category = []

        for c in range(len(self._corpus.categories)):
        
            for a in self._corpus.articles:
                if int(a.category.id[0]) == int(self._corpus.categories[c].id):
                    if category == []:
                        category = a.vector[:]
                    else:
                        paired_values = zip(category, a.vector)
                        category = []
                        for pair in paired_values:
                            category.append(sum(pair) / 2)
                        self._corpus.categories[c].average_vector = category
                        
        return self._corpus
      

        