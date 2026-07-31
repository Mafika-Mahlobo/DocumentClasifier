"""Article vectorize

This module implements the Vectorize class to convert article into vectors

"""


from typing import List
from collections import Counter
from services.csv_reader import CSVReader

class VectorizeTxt:
    """Creates a vector representing the number of each concept occurrences
       in an article

       Attributes:
            text (List[str]): List of strings containing articles, concepts, and categories
    
    """

    def __init__(self, text : List[str]) -> None:
        self._text = text


    def build_vector(self):

        words = self._text
        concepts = CSVReader().read_concepts()
        
        vector = [0 for _ in range(len(concepts))]

        word_count = Counter(words)
       

        for concept in concepts:
            
            count = word_count[concept.name]
            vector[concept.index] = count

        return vector