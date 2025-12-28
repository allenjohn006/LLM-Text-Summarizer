"""Text summarization module using Google Gemini API."""

import os
import google.generativeai as genai
from dotenv import load_dotenv, find_dotenv


def _load_api_key() -> str:
    """Load GEMINI_API_KEY from nearest .env (searching upward) with validation."""
    env_path = find_dotenv()
    load_dotenv(env_path)
    api_key = os.getenv("GEMINI_API_KEY", "").strip()

    # --- DEBUG SECTION ---
    if not api_key:
        print("❌ CRITICAL: GEMINI_API_KEY is empty or None!")
    else:
        print(f"✅ Key Loaded Successfully: {api_key[:4]}...{api_key[-4:]}")
        print(f"✅ Key Length: {len(api_key)} characters")
    # ---------------------

    if not api_key:
        raise RuntimeError("GEMINI_API_KEY is missing. Set it in the .env at project root.")
    return api_key


# Configure Gemini with validated key
genai.configure(api_key=_load_api_key())

class TextSummarizer:
    """A class for summarizing text using Google Gemini API."""
    
    def __init__(self):
        """Initialize the TextSummarizer with Gemini model."""
        self.model = genai.GenerativeModel("gemini-1.5-flash")
    
    def summarize(self, text: str) -> str:
        """
        Summarize the given text using Gemini API.
        
        Args:
            text: The text to summarize
            
        Returns:
            The summarized text
        """
        prompt = f"""
        Summarize the following text clearly and concisely:

        {text}
        """

        response = self.model.generate_content(prompt)
        return response.text.strip()


# Initialize global summarizer instance
_summarizer = TextSummarizer()


def summarize_text(text: str) -> str:
    """
    Standalone function to summarize text using the global TextSummarizer instance.
    
    Args:
        text: The text to summarize
        
    Returns:
        The summarized text
    """
    return _summarizer.summarize(text)
