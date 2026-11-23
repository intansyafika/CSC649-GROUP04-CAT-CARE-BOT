# CSC649-GROUP04-CAT-CARE-BOT
A domain-specific chatbot that answer cat care and breed questions using a custom Q&amp;A dataset and LLM. Group Project CSC649

This project is being developed locally using Visual Studio Code.

## Team
| Name | GitHub username | Role |
|------|-----------------|------|
| Intan | intansyafika | Project Leader |
| Reena | AmiraIzreena | Frontend Developer |
| Roha | rohadatul-radzuan | Backend Developer |
| Nurun | nrunjwa | Domain Specialist |

## Project Structure

- `app/` - chatbot interface
- `data/` - cat care dataset (Q&A pairs)
- `docs/` - project documentation
- `src/` - chatbot source code
- `tests/` - sample questions for testing

## Domain and dataset
Cat owners frequently face conflicting, unverified, or overwhelming advice online when trying to manage their pet's daily needs—ranging from nutrition and behavioral issues to recognizing early symptoms of illness. 

**Cat-Care Bot** addresses this problem by providing a specialized, domain-grounded conversational assistant. Instead of relying solely on generic LLM knowledge, the bot retrieves verified feline care guidelines to deliver accurate, accessible, and actionable answers for cat owners, while clearly reminding users to consult a licensed veterinarian for medical emergencies.

---
**dataset**
sources: 
1. https://www.petmd.com/cat/general-health/complete-cat-health-guide-every-life-stage
2. https://icatcare.org/cat-advice/cat-carer-guides
3. https://www.aspca.org/pet-care/cat-care/general-cat-care

Format: CSV (`data/cat_qa.csv`), structured as question-and-answer pairs across two columns: `Question` and `Answers`.

## Architecture

**Cat-Care Bot** uses a modular Python pipeline connecting a Gradio chat UI, string-similarity dataset retrieval, and the Google Gemini API:

1. **Chat Interface (`app/app.py`):** Built with **Gradio**, providing a web chat UI with user/bot message bubbles, suggested starter questions, a "New chat" reset button, and a veterinary disclaimer note. User queries are passed to `get_answer(question: str) -> str` in `src/chatbot.py`.
2. **Dataset Retrieval (`src/retrieval.py` & `data/cat_qa.csv`):** Loads Q&A pairs from `data/cat_qa.csv` using Python's `csv.DictReader` (`load_dataset()`) and compares the user's query against stored questions using `difflib.SequenceMatcher` (`find_best_match()` with a `0.4` similarity threshold) to retrieve the closest matching answer.
3. **LLM Response Generation (`src/model_client.py` & `google-genai`):** Initializes the Gemini client (`gemini-2.0-flash`) using the `google-genai` SDK and `GEMINI_API_KEY` from `.env`. Through `generate_response()`, it injects any matched dataset answer into a structured system prompt—or falls back to general knowledge with an AI disclaimer when no match exceeds the threshold—to generate friendly, grounded cat-care advice.

## Interface framework

We use **Gradio** for the chatbot interface (`app/app.py`).

Why Gradio:
- It is Python-only and runs locally with one command.
- It is already in `requirements.txt`.
- The UI only calls `get_answer(question)` from `src/chatbot.py`, so the
  frontend and backend can be developed separately.

Run: `python app/app.py`

## Model

**Primary Choice:** Google Gemini API 
**Reason:** It provides strong instruction following without requiring heavy local GPU resources. This allows all team members to run and test the chatbox easily. We will use it to process the custom Q&A context and generate natural cat care advice. 

**Fallback:** Hugging Face small instruct model (if API is unavailable during the demo).

**Environment Variables:** Requires 'GEMINI_API_KEY' (see '.env.example').No real API keys are committed to this repository.

## How to run
## Demo
## Limitations
## GenAI use
