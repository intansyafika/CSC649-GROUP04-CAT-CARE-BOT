import csv
import math
import os
import re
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


# ---------------------------------------------------------------------------
# Keyword matching: finds the Q&A pairs that share the most *important* words
# with the question (rare words count more than common ones). This copes with
# rephrased questions much better than comparing the raw letters of the text.
# ---------------------------------------------------------------------------
_STOP_WORDS = set(
    "a an the i my to of is are do does can how what why if want it in on for "
    "and or be get have has you your with that this me cat cats please".split()
)
_index_cache = {}


def _normalise(word):
    for suffix in ("ing", "es", "s", "ed"):
        if word.endswith(suffix) and len(word) - len(suffix) >= 3:
            return word[:-len(suffix)]
    return word


def _words(text):
    found = re.findall(r"[a-z]+", text.lower())
    return [_normalise(w) for w in found if w not in _STOP_WORDS]


def _build_index(dataset):
    docs = [set(_words(r.get('Question', '') + ' ' + r.get('Answer', ''))) for r in dataset]
    doc_freq = {}
    for doc in docs:
        for word in doc:
            doc_freq[word] = doc_freq.get(word, 0) + 1
    return docs, doc_freq


def find_top_matches(user_question, dataset, k=3):
    """Return up to k best Q&A pairs as dicts: question, answer, score.

    score is between 0 and 1 (how much of the question's important words
    were found in that Q&A pair). 1.0 means every important word matched.
    """
    if not dataset:
        return []

    key = id(dataset)
    if key not in _index_cache:
        _index_cache[key] = _build_index(dataset)
    docs, doc_freq = _index_cache[key]
    total = len(docs)

    def weight(word):
        return math.log(1 + total / doc_freq.get(word, 1))

    q_words = set(_words(user_question))
    if not q_words:
        return []
    total_weight = sum(weight(w) for w in q_words)

    scored = []
    for row, doc in zip(dataset, docs):
        matched = sum(weight(w) for w in q_words if w in doc)
        if matched > 0:
            scored.append({
                'question': row.get('Question', ''),
                'answer': row.get('Answer', ''),
                'score': matched / total_weight,
            })
    scored.sort(key=lambda m: m['score'], reverse=True)
    return scored[:k]


if __name__ == "__main__":
    dataset = load_dataset('data/cat_qa.csv')
    print(f"Loaded {len(dataset)} Q&A pairs from the dataset.")

    test_question = "What should I feed my cat?"
    print(f"\nUser question: {test_question}")

    for match in find_top_matches(test_question, dataset):
        print(f"{match['score']:.2f}  {match['question']}")