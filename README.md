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

Follow these steps in order. You only need to do steps 1 to 4 once.

### Before you start
- Install **Python 3** and **Git**. Check with `python --version` and `git --version`.
- Get a **Gemini API key** (ask the Backend Developer, or create one at https://aistudio.google.com/apikey).

### 1. Get the code
```
git clone https://github.com/intansyafika/CSC649-GROUP04-CAT-CARE-BOT.git
cd CSC649-GROUP04-CAT-CARE-BOT
```
You are now inside the project folder. Run all the next commands from here.

### 2. Create a virtual environment
A virtual environment is a private folder for this project's packages, so they don't
mix with other projects on your computer. You only create it once, but you must
**activate it every time** you open a new terminal.

**On Windows (PowerShell):**

a. Create the environment (this makes a `.venv` folder):
```
python -m venv .venv
```
b. Allow scripts to run in this terminal window only (needed once per window):
```
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
```
c. Activate it:
```
.venv\Scripts\Activate.ps1
```

**On macOS / Linux:**

a. Create the environment:
```
python3 -m venv .venv
```
b. Activate it:
```
source .venv/bin/activate
```

**How to know it worked:** `(.venv)` appears at the start of your terminal line, like this:
```
(.venv) PS C:\Users\you\CSC649-GROUP04-CAT-CARE-BOT>
```
If you don't see `(.venv)`, run the activate command (step c on Windows, step b on macOS / Linux) again.

### 3. Install the packages
```
pip install -r requirements.txt
```
This takes a few minutes the first time.

### 4. Add your API key
1. Copy `.env.example` and name the copy `.env`.
2. Open `.env` and replace `put-your-key-here` with your key:
   ```
   GEMINI_API_KEY=your-key-here
   ```
   No quotes and no spaces. Never commit `.env` or share your key.

### 5. Run the chatbot
```
python app/app.py
```
Open http://127.0.0.1:7860 in your browser and ask a question, for example
"How often should I feed my adult cat?". Press `Ctrl+C` in the terminal to stop.

Next time, you only need to activate the virtual environment (step 2, the activate
command) and run step 5.

### Troubleshooting
| Problem | Fix |
|---|---|
| `Missing GEMINI_API_KEY` | `.env` is missing, misspelled, or the variable name is wrong. It must be exactly `GEMINI_API_KEY`. |
| "Sorry, I couldn't get an answer right now" | The AI service is busy or the key is invalid. Check the terminal for the error and try again. |
| "The bot is taking too long to respond" | The AI service did not answer within 20 seconds. Wait a moment and ask again. |
| `(.venv)` does not appear | Run the activate command from step 2 again. |
| "The backend is not connected yet" | `src/chatbot.py` is missing. Ask the Backend Developer. |

## Demo
## Limitations
## GenAI use
