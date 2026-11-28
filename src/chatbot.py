"""Backend entry point used by the Gradio frontend (app/app.py).

Contract: get_answer(question: str, history: list | None = None) -> str
`history` is the recent conversation, a list of {"role", "content"} messages.
It is optional, so calling get_answer(question) still works.
"""

import re
from pathlib import Path

from src.retrieval import load_dataset, find_top_matches
from src.model_client import generate_response, OUT_OF_SCOPE_REPLY

DATASET_PATH = Path(__file__).resolve().parent.parent / "data" / "cat_qa.csv"
_dataset = load_dataset(str(DATASET_PATH))

FALLBACK_MESSAGE = (
    "Sorry, I couldn't find an answer right now. "
    "Please try again, or consult a veterinarian for urgent concerns."
)

OUT_OF_SCOPE_MESSAGE = OUT_OF_SCOPE_REPLY

# A match this strong (0 to 1) is safe to show as it is if Gemini is unavailable
STRONG_MATCH = 0.6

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
    "thanks": "You're very welcome! Let me know if you have any other cat care questions.",
    "bye": "Goodbye! Take care of your cat! 🐾"
}


def _clean(text):
    """Lowercase, drop punctuation and extra spaces: 'Hi!!' -> 'hi'."""
    return re.sub(r"\s+", " ", re.sub(r"[^\w\s]", "", text.lower())).strip()


def get_answer(question: str, history=None) -> str:
    # 1. Greetings and thanks are answered instantly (no AI call, no quota used)
    clean_q = _clean(question)
    if clean_q in GREETING_RESPONSES:
        return GREETING_RESPONSES[clean_q]

    # 2. Find the closest Q&A pairs in the dataset (best first)
    matches = find_top_matches(question, _dataset, k=3)

    # 3. Let Gemini answer from those matches and the recent conversation.
    #    It also refuses questions that are not about cats.
    try:
        return generate_response(question, matches, history)
    except Exception as e:
        print(f"LLM unavailable, using fallback: {e}")

    # 4. Gemini failed: use the dataset only if the match is strong
    if matches and matches[0]["score"] >= STRONG_MATCH:
        return matches[0]["answer"]
    return FALLBACK_MESSAGE