# src
**Backend Documentation**
This folder contains the core backend logic for the Cat Care Bot. It is responsible for loading the custom dataset, retrieving the most relevant information, and communicating with the Google Gemini API to generate natural, domain-specific responses.

## Backend Architecture Flow

1. **User Input:** The frontend (`app/app.py`) captures the user's message and sends it to the backend via the `get_answer()` function.
2. **Greeting & Intent Check (`chatbot.py`):** The backend first cleans the input. If the user is just saying hello (e.g., "Hi", "Assalamualaikum"), the bot responds instantly with a predefined greeting without needing to call the LLM.
3. **Retrieval (`retrieval.py`):** For actual questions, the backend searches the `data/cat_qa.csv` dataset using a string similarity algorithm (`difflib.SequenceMatcher`). It looks for the closest matching question.
4. **Out-of-Scope Filter:** If the user's question does not meet the similarity threshold (meaning it's not a cat-related question), the backend immediately rejects it with a polite out-of-scope message.
5. **Prompt Injection (`model_client.py`):** If a valid match is found, the retrieved answer is injected into a strict prompt template as "Context". 
6. **Generation (`model_client.py`):** The prompt (containing the user question + context + system persona) is sent to the Google Gemini API. Gemini generates a conversational, natural reply.
7. **Fallback Mechanism:** If the Gemini API is down or hits a quota limit, the backend gracefully falls back to returning the raw dataset answer so the chatbot never crashes during a demo.

## File Descriptions

- **`chatbot.py`**: The main entry point for the frontend. It exposes the `get_answer(question)` function. It orchestrates the entire pipeline, handles greeting dictionaries, manages out-of-scope rejections, and catches API errors gracefully.
- **`retrieval.py`**: Contains `load_dataset()` and `find_best_match()`. It uses Python's built-in `csv` and `difflib` modules. By keeping the threshold strict (0.6), it ensures the bot only answers questions related to cats.
- **`model_client.py`**: Contains the prompt engineering logic and API integration using the new `google-genai` SDK. It includes a `system_instruction` to ensure the AI acts strictly as a Cat Care Assistant, preventing it from giving hallucinated medical advice.

## Setup & Environment

To run the backend, ensure you have the required packages installed:
```bash
pip install -r requirements.txt