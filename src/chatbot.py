"""Backend entry point used by the Gradio frontend (app/app.py).

Contract: get_answer(question: str) -> str
"""
from pathlib import Path

from src.retrieval import load_dataset, find_best_match
from src.model_client import generate_response

DATASET_PATH = Path(__file__).resolve().parent.parent / "data" / "cat_qa.csv"
_dataset = load_dataset(str(DATASET_PATH))


def get_answer(question: str) -> str:
    context = find_best_match(question, _dataset)
    return generate_response(question, context)