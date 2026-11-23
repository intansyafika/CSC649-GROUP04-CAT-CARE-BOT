# app

# Chat Interface (app/)

The chat page for Cat Care Bot, built with [Gradio](https://www.gradio.app/).

## What it does
- Input box and send button.
- Conversation area with separate user and bot bubbles.
- Suggested questions, a "New chat" button and a vet-advice note.
- Calls `get_answer(question)` from `src/chatbot.py`. Until that exists, the bot
  shows a placeholder reply ("The backend is not connected yet").

## How to launch

Requires Python 3.12 (newer versions such as 3.15 may fail to install some packages).

1. From the repository root, create and activate a virtual environment.

Windows (PowerShell):

```bash
py -3.12 -m venv .venv
.venv\Scripts\Activate.ps1
```

macOS / Linux:

```bash
python3.12 -m venv .venv
source .venv/bin/activate
```

2. Install the packages:

```bash
pip install -r requirements.txt
```

3. Start the interface:

```bash
python app/app.py
```

4. Open the link shown in the terminal, usually http://127.0.0.1:7860.
   Press `Ctrl+C` in the terminal to stop it.

## Connecting the backend
`app.py` expects this function in `src/chatbot.py`:

```python
def get_answer(question: str) -> str: ...
```

