import csv
import os
from difflib import SequenceMatcher

def load_dataset(file_path='data/cat_qa.csv'):
    dataset = []
    if not os.path.exists(file_path):
        print(f"Dataset file not found: {file_path}")
        return dataset
    
    with open(file_path, mode='r', encoding='utf-8') as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            dataset.append(row)
    return dataset

def find_best_match(user_question, dataset, threshold=0.6):
    if not dataset:
        return None
    
    best_match = None
    highest_score = 0.0
    user_question_lower = user_question.lower()

    for row in dataset:
        dataset_question = row.get('Question', '').lower()
        score = SequenceMatcher(None, user_question_lower, dataset_question).ratio()

        if score > highest_score:
            highest_score = score
            best_match = row

    if highest_score >= threshold and best_match:
        print(f"Best match found (Score: {highest_score:.2f}): {best_match.get('Question')}")
        return best_match.get('Answer')
    else:
        print(f"No suitable match found. Highest score: {highest_score:.2f}")
        return None

if __name__ == "__main__":
    dataset = load_dataset('data/cat_qa.csv')
    print(f"Loaded {len(dataset)} Q&A pairs from the dataset.")

    test_question = "What should I feed my cat?"
    print(f"\nUser question: {test_question}")

    answer = find_best_match(test_question, dataset)

    if answer:
        print(f"Answer: {answer}")
    else:
        print("No answer found.")