"""CSVReader 

The module implement CSVReader service class to read input files and create Corpus and Article objects

"""

from models.corpus import Corpus
from models.category import Category
from models.article import Article
from models.concept import Concept
from models.concept_list import ConceptList
import csv
import sys

class CSVReader:

    """
    CSV reader class reads csv and txt files
    """

    def __init__(self):
        self._concepts = ConceptList()

    def read_concepts(self) -> ConceptList:

        with open('data/concepts.csv', 'r') as file:
            reader = csv.reader(file, delimiter=',', )
            concepts = next(reader)

        for c in range(len(concepts)):
            concept = Concept(concepts[c])
            self._concepts.add(concept)

        return self._concepts.get_list


    def read_corpus(self):

        concepts = self.read_concepts()

        with open('data/corpus.csv', 'r') as file:

            csv.field_size_limit(sys.maxsize)
            reader = csv.reader(file, delimiter=',', )

            category_list = []
            article_list = []
            for row in reader:
                if not row[0] in category_list:
                    category_list.append(row[0])

                article_list.append(Article(row[1], Category([row[0]]), row[2]))

        category_object_list = []

        for i in range(len(category_list)):
            category_object_list.append(Category(category_list[i]))

        corpus = Corpus(article_list, category_object_list, concepts)

        return corpus

    def read_unseen(self):

        with open('data/unseen.txt', 'r', encoding='utf-8') as file:
            txt = file.read()


        return txt.split()
    