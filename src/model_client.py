import os
from dotenv import load_dotenv
from google import genai

# Load environment variables
load_dotenv()

def setup_gemini_client():
    """Initializes and returns the new Gemini client."""
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("Missing GEMINI_API_KEY. Did you copy .env.example to .env?")
    # New SDK creates client instances directly
    return genai.Client(api_key=api_key)

def generate_response(user_question, context_answer):
    """
    Creates a prompt with context injection and sends it to Gemini using the new SDK.
    """
    client = setup_gemini_client()

    system_instruction = (
        "You are a helpful and friendly Cat Care Assistant. "
        "Your job is to answer questions about cat care and breeds. "
        "Use the provided context to answer the user's question. "
        "If the context does not contain the answer, politely say you don't know "
        "and advise them to consult a veterinarian."
    )

    if context_answer:
        prompt = f"""
        Context from our cat care database:
        {context_answer}

        User's Question: {user_question}

        Please provide a natural, conversational answer based on the context above.
        """
    else:
        prompt = f"""
        User's Question: {user_question}

        Note: No specific context was found in the database for this question.
        Please answer using your general knowledge, but remind the user that you are an AI.
        """

    # New SDK uses client.models.generate_content
    response = client.models.generate_content(
        model="gemini-3.8-flash",  # Recommended to use 2.0-flash, faster and more stable
        contents=prompt,
        config={
            "system_instruction": system_instruction
        }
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