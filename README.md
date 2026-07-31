# Document Classification System

## Overview

This project implements a simple document classification system in Python. It classifies an unseen academic article into one of several predefined categories based on the occurrence of concepts within the document.

The system uses concept frequency vectors, category average vectors, and the Euclidean Distance algorithm to determine the most appropriate category for an unseen document.

## Features

- Reads a list of concepts from `concepts.csv`
- Reads and processes a corpus of academic articles from `corpus.csv`
- Converts each article into a concept frequency vector
- Builds an average concept vector for each category
- Reads and vectorizes an unseen article from `unseen.txt`
- Classifies the unseen article using Euclidean Distance

## Project Structure

```text
project/
│
├── data/
│   ├── concepts.csv
│   ├── corpus.csv
│   └── unseen.txt
│
├── models/
│   ├── article.py
│   ├── category.py
│   ├── concept.py
│   ├── concept_list.py
│   └── corpus.py
│
├── services/
│   ├── classifier.py
│   ├── csv_reader.py
│   ├── distance_calculator.py
│   ├── matrix_builder.py
│   ├── vectorizer.py
│   └── vectorize_txt.py
│
├── main.py
└── README.md
```

## Requirements

- Python 3.10 or later
- No third-party libraries are required. The project uses only Python's standard library.

## Running the Project

Run the application from the project root using:

```bash
python main.py
```

The program will:

1. Load the concepts.
2. Load the article corpus.
3. Generate concept vectors for every article.
4. Build the category average matrix.
5. Read and vectorize the unseen article.
6. Calculate the Euclidean distance between the unseen article and each category.
7. Display the predicted category.

## Classification Method

Each document is represented as a vector containing the frequency of every concept in the concept list.

For each category, an average concept vector is calculated from all articles belonging to that category.

The unseen document is converted into a vector and compared against every category's average vector using the Euclidean Distance formula. The category with the smallest distance is selected as the predicted classification.

## Author

**Mafika Mahlobo**