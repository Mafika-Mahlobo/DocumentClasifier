from services.csv_reader import CSVReader
from services.vectorizer import Vectorize
from services.matrix_builder import Matrix
from services.distance_calculator import Distance
from services.vectorize_txt import VectorizeTxt

def classify() -> float:

    # Read corpus
    print('Reading corpus......')
    print('==================================================')
    reader = CSVReader()
    corpus = reader.read_corpus()

    # Create Vectors
    print('Processing data....')
    print('==================================================')
    vectorizer = Vectorize(corpus)
    vectorized_corpus = vectorizer.build_vectors()

    # Calculating average vectors
    matrix = Matrix(vectorized_corpus)
    final_corpus = matrix.matrix_build()


    print('processing input file (unseen.txt)....')
    print('====================================================')
    unseen_txt = reader.read_unseen()
    text_vector = VectorizeTxt(unseen_txt)

    unseen_vector = text_vector.build_vector()
    distance_calculator = Distance(final_corpus, unseen_vector)


    prediction = distance_calculator.calculate()

    return prediction