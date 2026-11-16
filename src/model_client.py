import os
from dotenv import load_dotenv

load_dotenv()

def generate_response(prompt: str,context: str): -> str:
    """
    Placeholder function to generate a response using the chosen model.
    Currently returns a mock response for testing the pipeline.
    """
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    return "Error: GEMINI_API_KEY is not set in the environment variables."

mock_reply = f"[Backend Skeleton] I received your prompt: '{prompt}' with context: '{context}'. This is a mock response."
return mock_reply