
 """Backend entry point used by the Gradio frontend (app/app.py).

"""Backend entry point used by the Gradio frontend (app/app.py).
e33fe4fe397556d6110cfadae7897e72f32aa717

Contract: get_answer(question: str) -> str
"""
from pathlib import Path

from src.retrieval import load_dataset, find_best_match
from src.model_client import generate_response

DATASET_PATH = Path(__file__).resolve().parent.parent / "data" / "cat_qa.csv"
_dataset = load_dataset(str(DATASET_PATH))

FALLBACK_MESSAGE = (
    "Sorry, I couldn't find an answer right now. "
    "Please try again, or consult a veterinarian for urgent concerns."
)


def get_answer(question: str) -> str:
    context = find_best_match(question, _dataset)
    try:
        return generate_response(question, context)
    except Exception as e:
        # LLM unavailable (e.g. 503 / quota): use the dataset answer if we have one
        print(f"LLM unavailable, using fallback: {e}")
        return context or FALLBACK_MESSAGE
