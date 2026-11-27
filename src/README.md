# src
Backend: model/API integration, retrieval and prompt templates

This folder contains the core backend logic for the Cat Care Bot. It is responsible for loading the custom dataset, finding the most relevant information, and communicating with the LLM (Google Gemini) to generate a natural response.

## Backend Architecture Flow
1. **User Input** -> The frontend (`app/app.py`) sends the user's question to the backend.
2. **Retrieval (`retrieval.py`)** -> The backend loads `data/cat_qa.csv` and uses a string similarity algorithm to find the closest matching Q&A pair.
3. **Prompt Injection (`model_client.py`)** -> The matched answer is injected into a strict prompt template along with a system instruction.
4. **Generation (`model_client.py`)** -> The prompt is sent to the Google Gemini API, which generates a conversational reply based on the provided context.
5. **Fallback (`chatbot.py`)** -> If the question is outside the dataset, the bot replies with a polite out-of-scope message. If the API fails, it falls back to the raw dataset answer.

## Files Description

- **`chatbot.py`**: The main entry point for the frontend. It exposes the `get_answer(question)` function which orchestrates the retrieval and generation process. It also handles robust error catching.
- **`retrieval.py`**: Contains `load_dataset()` and `find_best_match()`. It uses Python's built-in `csv` and `difflib` modules to find the best matching question without needing heavy external libraries.
- **`model_client.py`**: Contains the prompt engineering logic and API integration using the new `google-genai` SDK. It includes a `system_instruction` to ensure the AI acts as a Cat Care Assistant and does not hallucinate medical advice.

## Setup & Environment
To run the backend, ensure you have the required packages installed from `requirements.txt`. You must also create a `.env` file in the root directory containing your `GEMINI_API_KEY`. (Refer to `.env.example`).
