import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

def setup_gemini_client():
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("Missing GEMINI_API_KEY. Did you copy .env.example to .env?")
    return genai.Client(api_key=api_key)

def generate_response(user_question, context_answer):
    client = setup_gemini_client()

    # 1. This is where we teach the AI its strict boundaries
    system_instruction = (
        "You are a helpful, polite, and professional Cat Care Assistant. "
        "Your ONLY purpose is to answer questions about cats, their health, breeds, and care. "
        
        "RULES:\n"
        "1. If the user greets you (e.g., Hi, Assalamualaikum, Hello), reply with a warm greeting.\n"
        "2. If the user asks a question OUTSIDE of cat care (e.g., math, politics, other animals), "
        "you must politely refuse and say: 'I am a Cat Care Assistant, so I can only answer questions related to cats.'\n"
        "3. If the user asks a cat-related question, you must answer it.\n"
        "   - If 'Context' is provided below, use it to formulate your answer.\n"
        "   - If 'Context' says 'None', it means the specific question is not in our database. "
        "In this case, use your general knowledge about cats to answer accurately and naturally."
    )

    # 2. Prepare the context
    if context_answer:
        context_text = context_answer
    else:
        context_text = "None (This specific question is not in our database. Please use your general cat knowledge to answer.)"

    # 3. Create the prompt
    prompt = f"""
    Context from database: 
    {context_text}

    User's Question: {user_question}
    """

    # 4. Call Gemini
    response = client.models.generate_content(
        model="gemini-3.8-flash", 
        contents=prompt,
        config={
            "system_instruction": system_instruction,
            "temperature": 0.3, # Keep it low so it follows rules strictly
        }
    )

    return response.text