# src
**Backend Documentation by Rohadatul Akma**

This folder contains the core backend logic for the Cat Care Bot. It is responsible for loading the custom dataset, retrieving the most relevant information, and communicating with the Google Gemini API to generate natural, domain-specific responses. It also maintains conversation memory to handle follow-up questions.

## Backend Architecture Flow

1. **User Input & History:** The frontend (`app/app.py`) captures the user's message and sends it to the backend via `get_answer(question, history)`. The `history` allows the bot to understand follow-up questions (e.g., "what about once a day?").
2. **Greeting & Intent Check (`chatbot.py`):** The backend cleans the input using regex. If the user is just saying hello (e.g., "Hi", "Assalamualaikum"), the bot responds instantly with a predefined greeting without calling the LLM (saving API quota).
3. **Advanced Retrieval (`retrieval.py`):** For actual questions, the backend searches the `data/cat_qa.csv` dataset. Instead of simple string matching, it uses a custom keyword-weighting algorithm (similar to TF-IDF). It filters out stop words, normalizes suffixes, and finds the top 3 most relevant Q&A pairs based on shared important words.
4. **Prompt Injection & Scope Enforcement (`model_client.py`):** The top matches are injected into the prompt as "Context". The system instruction strictly forbids Gemini from answering non-cat questions. If the question is out of scope, it returns a specific `OUT_OF_SCOPE_REPLY`.
5. **Generation (`model_client.py`):** The prompt (Question + Context + History + System Persona) is sent to the `gemini-3.5-flash-lite` model. 
6. **Fallback Mechanism:** If the Gemini API is down or hits a quota limit, the backend gracefully falls back to returning the raw dataset answer (if the match score is strong, `>= 0.6`) so the chatbot never crashes during a demo.

## File Descriptions

- **`chatbot.py`**: The main entry point. It exposes `get_answer(question, history)`. It handles multi-language greetings, routes the query to the retrieval system, and manages the fallback logic if the LLM is unavailable.
- **`retrieval.py`**: Contains `load_dataset()` and `find_top_matches()`. It uses mathematical weighting (via the `math` module) to calculate how important a word is. It returns the top 3 matches with a normalized score between 0 and 1.
- **`model_client.py`**: Contains the prompt engineering and API integration. It defines the strict `SYSTEM_INSTRUCTION` (persona, rules, scope boundaries) and formats the conversation history and context before sending the request to Gemini.

## Setup & Environment

To run the backend, ensure you have the required packages installed:
```bash
pip install -r requirements.txt