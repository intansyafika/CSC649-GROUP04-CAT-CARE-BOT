"""Backend entry point used by the Gradio frontend (app/app.py).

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

OUT_OF_SCOPE_MESSAGE = (
    "I'm a Cat Care Assistant, so I can only answer questions related to cats, "
    "their health, and their breeds. Please ask me a cat-related question! 🐈"
)

# Dictionary mapping the user's greeting to a specific response
GREETING_RESPONSES = {
    "hi": "Hi there! I'm your Cat Care Assistant. How can I help you and your cat today? 🐾",
    "hii": "Hi there! I'm your Cat Care Assistant. How can I help you and your cat today? 🐾",
    "hello": "Hello! How can I assist you with your cat's care today? 🐈",
    "hey": "Hey! What cat-related question do you have for me?",
    "assalamualaikum": "Waalaikummussalam! I'm here to help with any cat care questions you have. 🐾",
    "salam": "Waalaikumsalam! How can I help you with your cat today?",
    "good morning": "Good morning! How can I help you care for your cat today? ☀️",
    "good afternoon": "Good afternoon! What cat care questions do you have?",
    "good evening": "Good evening! How can I assist you with your feline friend?",
    "bonjour": "Bonjour! I'm your Cat Care Assistant. How can I help you today?",
    "thank you": "You're very welcome! Let me know if you have any other cat care questions.",
    "bye": "Goodbye! Take care of your cat! 🐾"
}

def get_answer(question: str) -> str:
    # 1. Clean the user input (make it lowercase and remove extra spaces)
    clean_q = question.lower().strip()
    
    # 2. Check if the exact question matches our greeting dictionary
    if clean_q in GREETING_RESPONSES:
        return GREETING_RESPONSES[clean_q]
        
    # 3. Find the best match in the dataset
    context = find_best_match(question, _dataset)
    
    # 4. If NO context is found (or the match score was too low), reject the question
    if not context:
        print(f"Question out of scope: {question}")
        return OUT_OF_SCOPE_MESSAGE
        
    # 5. If we have a good match, let Gemini answer using that context
    try:
        return generate_response(question, context)
    except Exception as e:
        print(f"LLM unavailable, using fallback: {e}")
        return context or FALLBACK_MESSAGE