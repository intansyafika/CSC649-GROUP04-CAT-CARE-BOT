import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

# Load environment variables
load_dotenv()

MODEL_NAME = "gemini-3.5-flash-lite"

# What the bot says when the question is not about cats
OUT_OF_SCOPE_REPLY = (
    "I'm a Cat Care Assistant, so I can only answer questions related to cats, "
    "their health, and their breeds. Please ask me a cat-related question! 🐈"
)

SYSTEM_INSTRUCTION = f"""You are Cat Care Bot, a friendly assistant that only helps with cat care, \
behaviour, food, health and breeds.

Follow these rules:
1. Greetings, thanks or goodbyes: reply warmly in one short sentence and invite a cat question.
2. If the question is not about cats, reply with exactly this sentence and nothing else: \
"{OUT_OF_SCOPE_REPLY}"
3. If the context from our database answers the question, answer using it in a natural, \
conversational way. Do not invent facts that are not in the context.
4. If the question is about cats but the context does not answer it, say that this is not in \
our cat care database, give at most two sentences of general guidance, and advise consulting a \
veterinarian. Never diagnose.
5. Use the recent conversation to understand follow-up questions (for example "what about once \
a day?" continues the previous topic).
6. Keep the answer short (under 120 words)."""


def setup_gemini_client():
    """Initializes and returns the new Gemini client."""
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("Missing GEMINI_API_KEY. Did you copy .env.example to .env?")
    try:
        # Give up after 10 seconds and do not retry, so the fallback answers quickly
        options = types.HttpOptions(
            timeout=15_000,
            retry_options=types.HttpRetryOptions(attempts=1),
        )
        return genai.Client(api_key=api_key, http_options=options)
    except Exception:
        # Older library versions do not have these options
        return genai.Client(api_key=api_key)


def _format_context(context):
    """Accepts one answer (text) or a list of {question, answer} matches."""
    if not context:
        return "No relevant entry was found in the database."
    if isinstance(context, str):
        return context
    lines = []
    for item in context:
        lines.append(f"Q: {item['question']}\nA: {item['answer']}")
    return "\n\n".join(lines)


def _format_history(history):
    if not history:
        return "(none)"
    lines = []
    for message in history[-6:]:
        who = "User" if message.get("role") == "user" else "Bot"
        lines.append(f"{who}: {message.get('content', '')}")
    return "\n".join(lines)


def generate_response(user_question, context=None, history=None):
    """
    Sends the question, the closest database entries and the recent
    conversation to Gemini, and returns the reply text.
    """
    client = setup_gemini_client()

    prompt = f"""Context from our cat care database:
{_format_context(context)}

Recent conversation:
{_format_history(history)}

User's question: {user_question}"""

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt,
        config={"system_instruction": SYSTEM_INSTRUCTION},
    )
    return response.text


if __name__ == "__main__":
    print("Testing prompt template with new SDK...")

    fake_context = "Feed adult cats twice a day with high-protein wet food."
    test_question = "How often should I feed my cat?"

    print(f"Question: {test_question}")
    print("Gemini is thinking...")

    try:
        answer = generate_response(test_question, fake_context)
        print("\n--- AI Response ---")
        print(answer)
    except Exception as e:
        print(f"Error: {e}")