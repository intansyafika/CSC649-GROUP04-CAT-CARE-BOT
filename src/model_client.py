import os
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()

def setup_gemini_client():
    """
    Loads the GEMINIAPI_KEY from environment variables and configures the Google Generative AI client with it.
    """
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("GEMINI_API_KEY is not set in the environment variables. Did you copy .env.example to .env?")

    genai.configure(api_key=api_key)
    print("Google Generative AI client configured successfully with GEMINIAPI_KEY.")

    if __name__ == "__main__":
        setup_gemini_client()