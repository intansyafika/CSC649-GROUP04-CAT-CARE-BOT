from pathlib import Path

from src.retrieval import load_dataset, find_best_match
from src.model_client import generate_response

DATASET_PATH = Path(__file__).resolve().parent.parent / "data" / "cat_qa.csv"
_dataset = load_dataset(str(DATASET_PATH))

FALLBACK_MESSAGE = (
    "Sorry, I couldn't find an answer right now. "
    "Please try again, or consult a veterinarian for urgent concerns."
)

OUT_OF_SCOPE_MESSAGE = (
    "I'm a Cat Care Assistant, so I can only answer questions related to cats, "
    "their health, and their breeds. Please ask me a cat-related question! 🐈"
)

def get_answer(question: str) -> str:
    context = find_best_match(question, _dataset)
    
    # If no context is found, the question is outside our dataset
    if not context:
        print("Question outside dataset scope. Returning fallback message.")
        return OUT_OF_SCOPE_MESSAGE
        
    try:
        return generate_response(question, context)
    except Exception as e:
        print(f"LLM unavailable, using fallback: {e}")
        return context or FALLBACK_MESSAGE