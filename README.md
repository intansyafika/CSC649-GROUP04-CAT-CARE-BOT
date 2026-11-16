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
## Architecture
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
