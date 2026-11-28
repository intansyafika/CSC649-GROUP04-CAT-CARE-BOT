"""Cat Care Bot - Gradio chat interface.

Run from the repository root:
    python app/app.py
"""
import inspect
import sys
from concurrent.futures import ThreadPoolExecutor, TimeoutError as ReplyTimeout
from pathlib import Path

import gradio as gr
from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
load_dotenv(ROOT / ".env")  # API keys stay in .env (git-ignored)

try:
    # Backend contract: get_answer(question: str) -> str
    from src.chatbot import get_answer
except ImportError:
    def get_answer(question: str) -> str:
        return ("The backend is not connected yet. The Backend Developer needs "
                "to provide get_answer(question) in src/chatbot.py.")

WELCOME = ("Hi, I'm Cat Care Bot! 🐱 Ask me anything about cat care, "
           "behaviour, food or breeds.")
REPLY_TIMEOUT_SECONDS = 20
TIMEOUT_MESSAGE = ("The bot is taking too long to respond. "
                   "Please try again in a moment. 🐾")
_executor = ThreadPoolExecutor(max_workers=4)
SUGGESTIONS = [
    "How often should I feed my adult cat?",
    "What human foods are toxic to cats?",
    "Why does my cat knead on blankets?",
    "How can I stop my cat scratching furniture?",
]

MASCOT = """
<svg viewBox="0 0 120 120" width="64" height="64" aria-hidden="true">
  <path d="M22 54 L28 14 L52 34 Z" fill="#F4A261"/>
  <path d="M98 54 L92 14 L68 34 Z" fill="#F4A261"/>
  <path d="M29 40 L31 24 L43 33 Z" fill="#FFD9B8"/>
  <path d="M91 40 L89 24 L77 33 Z" fill="#FFD9B8"/>
  <ellipse cx="60" cy="68" rx="42" ry="38" fill="#F9B97C"/>
  <ellipse cx="60" cy="80" rx="20" ry="14" fill="#FFF3E4"/>
  <ellipse cx="44" cy="62" rx="5" ry="6.5" fill="#5B4033"/>
  <ellipse cx="76" cy="62" rx="5" ry="6.5" fill="#5B4033"/>
  <circle cx="45.5" cy="60" r="1.6" fill="#fff"/>
  <circle cx="77.5" cy="60" r="1.6" fill="#fff"/>
  <path d="M54 73 H66 L60 80 Z" fill="#E5877A"/>
  <path d="M60 80 Q55 88 49 84 M60 80 Q65 88 71 84" stroke="#5B4033"
        stroke-width="2" fill="none" stroke-linecap="round"/>
  <g stroke="#5B4033" stroke-width="1.6" stroke-linecap="round" opacity=".6">
    <path d="M30 76 H12 M31 83 L14 90"/><path d="M90 76 H108 M89 83 L106 90"/>
  </g>
  <ellipse cx="34" cy="74" rx="6" ry="4" fill="#F4A08A" opacity=".5"/>
  <ellipse cx="86" cy="74" rx="6" ry="4" fill="#F4A08A" opacity=".5"/>
</svg>
"""

HEADER = f"""
<div class="pa-header">
  {MASCOT}
  <div><h1>Cat Care Bot</h1><p>Your cat assistant</p></div>
</div>
"""
NOTE = ('<p class="pa-note">General information only, not veterinary advice. '
        'If your cat seems unwell, please see a vet.</p>')

PAW = ("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='140' "
       "height='140' viewBox='0 0 24 24' fill='%23F4A261' opacity='.13'%3E"
       "%3Cellipse cx='12' cy='16' rx='4.5' ry='3.6'/%3E%3Ccircle cx='6.2' cy='10.8' r='1.8'/%3E"
       "%3Ccircle cx='10' cy='7.6' r='1.8'/%3E%3Ccircle cx='14' cy='7.6' r='1.8'/%3E"
       "%3Ccircle cx='17.8' cy='10.8' r='1.8'/%3E%3C/svg%3E")

CSS = """
:root {
  --cream:#FFF6E9; --cream-2:#FCEBD3; --orange:#F4A261; --orange-soft:#FAD3AE;
  --brown:#6B4A38; --brown-soft:#A98468;
}
body, .gradio-container {
  background-color: var(--cream) !important;
  background-image: url("PAWURL") !important; background-size: 140px;
  font-family: "Nunito", system-ui, sans-serif !important; color: var(--brown);
}
.gradio-container { max-width: 760px !important; margin: 0 auto !important; }
footer { display: none !important; }
.pa-header {
  display:flex; align-items:center; gap:14px; background:#fff; border-radius:24px;
  padding:12px 18px; box-shadow:0 4px 18px rgba(107,74,56,.08);
}
.pa-header h1 { margin:0; font-size:1.35rem; font-weight:800; color:var(--brown); }
.pa-header p { margin:0; font-size:.85rem; color:var(--brown-soft); }
.pa-note { text-align:center; font-size:.75rem; color:var(--brown-soft); margin:4px 0 0; }
#chat { background: transparent !important; border: 0 !important; box-shadow: none !important;
        padding: 0 !important; overflow: hidden; }
#chat .bubble-wrap, #chat .message-wrap { background: transparent !important; padding: 8px 4px !important; }
#chat * { box-sizing: border-box; max-width: 100%; }
.gradio-container, .gradio-container * { --body-text-color: #6B4A38; }
.gradio-container { padding: 12px !important; }
#chat .icon-button-wrapper { display: none !important; }
#chat .message .message, #chat .panel-full-width, #chat .message-content {
  background: transparent !important; box-shadow: none !important; border: 0 !important; }
#chat .message { padding: 0 !important; }
#chat .message-content { padding: 10px 16px !important; }
#chat .user, #chat .user * { color: #fff !important; }
#chat .bubble-wrap, #chat .message-wrap { margin: 0 !important; }
#chat .message { border-radius: 20px !important; line-height: 1.5; box-shadow: 0 2px 8px rgba(107,74,56,.07); }
#chat .bot, #chat .bot .message { background:#fff !important; color:var(--brown) !important; border:0 !important; }
#chat .user, #chat .user .message { background:var(--orange) !important; color:#fff !important; border:0 !important; }
.chip { background:var(--cream-2) !important; border:1.5px solid var(--orange-soft) !important;
        color:var(--brown) !important; border-radius:999px !important; font-size:.88rem !important; }
.chip:hover { background:var(--orange-soft) !important; }
#box textarea { background:#fff !important; border:0 !important; border-radius:999px !important;
                padding:12px 20px !important; box-shadow:0 4px 18px rgba(107,74,56,.1); color:var(--brown); }
#send { background:var(--orange) !important; color:#fff !important; border:0 !important;
        border-radius:999px !important; font-weight:700; }
#send:hover { background:#EE9548 !important; }
#new { background:var(--cream-2) !important; color:var(--brown) !important; border:0 !important;
       border-radius:999px !important; }
#new:hover { background:var(--orange-soft) !important; }
/* ---- compact layout: everything fits in one screen, only the chat scrolls ---- */
.gradio-container { padding: 8px !important; min-height: 0 !important; }
.gradio-container { min-width: 0 !important; max-width: min(760px, 100%) !important; }
.pa-header { padding: 6px 14px; }
.pa-header svg { width: 44px; height: 44px; }
#chips { display: grid !important; grid-template-columns: repeat(auto-fit, minmax(160px, 1fr)); gap: 8px; }
#chips .chip { white-space: normal; line-height: 1.25; padding: 6px 12px; min-width: 0 !important; }
#inputrow { flex-wrap: nowrap !important; gap: 8px; }
#inputrow #send, #inputrow #new { min-width: 0 !important; padding: 0 14px; }
.pa-note { margin: 0; }
.gradio-container .main { padding: 0 !important; }
.gradio-container .column { gap: 8px !important; }
.gradio-container .html-container { padding: 0 !important; }
.gradio-container .main, .gradio-container .wrap, .gradio-container main,
.gradio-container .column { min-width: 0 !important; max-width: 100% !important; }
#chips, #inputrow { min-width: 0 !important; max-width: 100% !important; }
/* the message box keeps a normal height even when the popup was hidden while loading */
#box textarea { height: 48px !important; min-height: 48px !important; max-height: 96px !important; }
/* ---- inside the website popup: fill the whole popup ---- */
html.embedded, html.embedded body { background-color: var(--cream) !important; }
html.embedded .gradio-container { width: 100% !important; max-width: 100% !important; margin: 0 !important; }
/* big popup: the buttons fit in one row, so the chat can be taller */
html.embedded-big #chat { height: calc(100vh - 270px) !important; }
""".replace("PAWURL", PAW)

# Always use the light theme, even when the browser/OS is in dark mode.
HEAD = """<script>
(function () {
  var u = new URL(window.location.href);
  if (u.searchParams.get('__theme') !== 'light') {
    u.searchParams.set('__theme', 'light');
    window.location.replace(u.toString());
  }
})();
// mark the page when it is shown inside the website popup (iframe)
function markEmbedded() {
  var inPopup = window.self !== window.top;
  var root = document.documentElement;
  root.classList.toggle('embedded', inPopup);
  root.classList.toggle('embedded-big', inPopup && window.innerWidth >= 1000);
}
markEmbedded();
window.addEventListener('resize', markEmbedded);
</script>"""

THEME = gr.themes.Soft(primary_hue="orange", font=[gr.themes.GoogleFont("Nunito"), "system-ui", "sans-serif"])


def initial():
    return [{"role": "assistant", "content": WELCOME}]

def ask_backend(message, past):
    """Call the backend. Send the recent conversation too, if the backend accepts it."""
    if len(inspect.signature(get_answer).parameters) > 1:
        return get_answer(message, past)
    return get_answer(message)


def reply(message, history):
    message = (message or "").strip()
    if not message:
        return "", history
    # the last few turns (without the welcome text) help the bot understand follow-ups
    past = [m for m in history if m["content"] != WELCOME][-6:]
    history = history + [{"role": "user", "content": message}]
    try:
        answer = _executor.submit(ask_backend, message, past).result(
            timeout=REPLY_TIMEOUT_SECONDS)
    except ReplyTimeout:
        answer = TIMEOUT_MESSAGE
    except Exception:
        answer = "Sorry, I couldn't get an answer right now. Please try again. 🐾"
    return "", history + [{"role": "assistant", "content": answer}]

def reply_stream(message, history):
    """Show the user's bubble and a typing indicator first, then the answer."""
    message = (message or "").strip()
    if not message:
        yield "", history
        return
    history = history + [{"role": "user", "content": message},
                         {"role": "assistant", "content": "🐾 *typing…*"}]
    yield "", history
    _, final = reply(message, history[:-2])
    yield "", final


with gr.Blocks(title="Cat Care Bot") as demo:
    gr.HTML(HEADER)
    chat = gr.Chatbot(value=initial(), elem_id="chat", height="calc(100vh - 331px)",
                      show_label=False, layout="bubble")
    with gr.Row(elem_id="chips"):
        chips = [gr.Button(q, elem_classes="chip", size="sm") for q in SUGGESTIONS]

    with gr.Row(equal_height=True, elem_id="inputrow"):
        box = gr.Textbox(placeholder="Ask about your cat…", show_label=False,
                         container=False, scale=8, elem_id="box", max_lines=3)
        send = gr.Button("Send", elem_id="send", scale=1, min_width=70)
        new = gr.Button("New chat", elem_id="new", scale=1, min_width=90)
    gr.HTML(NOTE)

    box.submit(reply_stream, [box, chat], [box, chat])
    send.click(reply_stream, [box, chat], [box, chat])
    for b, q in zip(chips, SUGGESTIONS):
        b.click(lambda h, q=q: q, chat, box).then(reply_stream, [box, chat], [box, chat])
    new.click(initial, None, chat)

if __name__ == "__main__":
    demo.launch(theme=THEME, css=CSS, head=HEAD)