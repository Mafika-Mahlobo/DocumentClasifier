"""Document classifier

This script implement a simple document classifier.

"""
from services.classifier import classify

if __name__ == '__main__':

    input('Welcome to DocumentClassifier. Press Enter to start.')
    print()

    prediction = classify()
    print(f'The article in unseen.txt belongs to category {prediction}')