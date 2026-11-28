"""Backend entry point used by the Gradio frontend (app/app.py)."""
from pathlib import Path
from src.retrieval import load_dataset, find_best_match
from src.model_client import generate_response

DATASET_PATH = Path(__file__).resolve().parent.parent / "data" / "cat_qa.csv"
_dataset = load_dataset(str(DATASET_PATH))

FALLBACK_MESSAGE = (
    "Sorry, my AI service is currently unavailable. "
    "Please try again later, or consult a veterinarian for urgent concerns."
)

def get_answer(question: str) -> str:
    # 1. Try to find the exact context in the dataset
    context = find_best_match(question, _dataset)
    
    # 2. Send the question and context to Gemini
    try:
        return generate_response(question, context)
    except Exception as e:
        print(f"LLM unavailable, using fallback: {e}")
        # If the API fails, and we found a match in the CSV, return the CSV answer.
        # If we didn't find a match, return the fallback message.
        return context or FALLBACK_MESSAGE