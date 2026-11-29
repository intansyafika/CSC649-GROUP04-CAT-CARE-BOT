# CSC649-GROUP04-CAT-CARE-BOT
A domain-specific chatbot that answer cat care and breed questions using a custom Q&amp;A dataset and LLM. Group Project CSC649

This project is being developed locally using Visual Studio Code.

## Team
| Name | GitHub username | Role |
|------|-----------------|------|
| Intan | intansyafika | Project Leader |
| Reena | AmiraIzreena | Frontend Developer |
| Roha | rohadatulakma5-rgb | Backend Developer |
| Nurun | nrunjwa | Domain Specialist |

## Project Structure

- `app/` - chatbot interface (Gradio chat in `app.py`, demo website in `site/`)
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

Format: CSV (`data/cat_qa.csv`) 39 question-and-answer pairs across two columns: `Question` and `Answer`. The answers are written or summarised by the team from the sources above.

## Architecture

![Architecture diagram](docs/architecture.png)
![System flow diagram](docs/system-flow.png)

**Cat-Care Bot** is a Python pipeline: a Gradio chat interface, keyword-based dataset retrieval, and the Google Gemini API.

1. **Chat interface (`app/app.py`):** a Gradio chat window (message bubbles, suggested questions, typing indicator, "New chat", timeout message, veterinary disclaimer). It sends the question and the last few messages to `get_answer(question, history)` in `src/chatbot.py`. A demo website in `app/site/` shows the chat as a popup.
2. **Retrieval (`src/retrieval.py`, `data/cat_qa.csv`):** loads the Q&A pairs and finds the 3 pairs that share the most important words with the question (`find_top_matches()`). Rare words count more than common ones, so rephrased questions still match.
3. **Answer generation (`src/model_client.py`, `src/chatbot.py`):** the 3 closest pairs and the recent conversation are sent to Gemini (`gemini-3.5-flash-lite`) with instructions to answer from that context, to refuse questions that are not about cats, and to advise a veterinarian when the dataset does not cover the question. Simple greetings are answered directly. The API key is read from `.env`.

## Interface framework

The interface has two parts:

- **Chat (Gradio, `app/app.py`):** the chat window with message bubbles, suggested questions, a typing indicator, a "New chat" button, a message when the backend is slow, and a veterinary disclaimer. It sends the question and the last few messages to `get_answer` in `src/chatbot.py`.
- **Demo website (`app/site/`):** a simple vet clinic page in plain HTML, CSS and JavaScript. A round cat button opens the chat as a popup, and an enlarge button makes the popup bigger. The popup is the Gradio chat shown inside the page, so the chat app must be running.

Why Gradio:
- It is Python-only and runs locally with one command.
- It is already in `requirements.txt`.
- The UI only calls `get_answer`, so the frontend and backend can be developed separately.

Run: `python app/app.py`, then see "How to run" below.

## Model

**Model:** Google Gemini API, `gemini-3.5-flash-lite` (set in `src/model_client.py`).

**Reason:** it follows instructions well, answers quickly, and needs no GPU, so every team member can run and test the chatbot on a laptop. It rewrites the matched dataset answers into natural cat care advice.

**When the AI service is unavailable** (busy or quota used up), the bot cannot generate a reply, so it shows a short apology message. The free tier is limited (about 20 requests a day per model), so each team member uses their own API key.

**Environment variable:** `GEMINI_API_KEY` (see `.env.example`). No real API keys are committed to this repository.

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
Keep this terminal open. Then choose one:

- **Chat only:** open http://127.0.0.1:7860 in your browser.
- **Chat on the demo website:** open the file `app/site/index.html` (double-click it) and click the round cat button at the bottom right. The chat opens as a popup.

Ask a question, for example "How often should I feed my adult cat?". Press `Ctrl+C` in the terminal to stop.

Next time, you only need to activate the virtual environment (step 2, the activate command) and run step 5.

### Troubleshooting
| Problem | Fix |
|---|---|
| `Missing GEMINI_API_KEY` | `.env` is missing, misspelled, or the variable name is wrong. It must be exactly `GEMINI_API_KEY`. |
| "Sorry, I couldn't get an answer right now" | The AI service is busy or the key is invalid. Check the terminal for the error and try again. |
| "The bot is taking too long to respond" | The AI service did not answer within 20 seconds. Wait a moment and ask again. |
| `(.venv)` does not appear | Run the activate command from step 2 again. |
| "The backend is not connected yet" | `src/chatbot.py` is missing. Ask the Backend Developer. |
| The popup on the demo website is empty ("refused to connect") | The chat app is not running. Start `python app/app.py` first and check it says port 7860. |

## Project Demonstration

Watch our CAT CARE BOT system demonstration video:

[Click here to watch the project demo](https://drive.google.com/drive/folders/1dBBfGJRXVAWDLLVpiI50n1tR92wPmPbP?usp=drive_link)

## Limitations

- The dataset is small (39 Q&A pairs), so some cat questions are not covered. The bot then gives short general advice and recommends a veterinarian.
- Retrieval is based on shared words, so unusual wording or spelling mistakes can still miss the right answer.
- The bot depends on the Gemini API. The free tier has daily limits and is sometimes busy or slow.
- It remembers only the last few messages of a conversation, and nothing after "New chat".
- It is mainly in English, with a few greetings in other languages.
- The demo website popup needs the chat app to be running.
- General information only. It does not diagnose and it is not veterinary advice.

## GenAI Use and Declaration

The following documents contain the individual Generative AI declarations submitted by each group member.

| Group Member | GenAI Declaration |
|---|---|
| Intan | [View PDF](docs/Perisytiharan-KBG-intan.pdf) |
| Reena | [View PDF](docs/Perisytiharan-KBG-amira.pdf) |
| Roha | [View PDF](docs/Perisytiharan-KBG-roha.pdf) |
| Nurun | [View PDF](docs/Perisytiharan-KBG-nurun.pdf) |
