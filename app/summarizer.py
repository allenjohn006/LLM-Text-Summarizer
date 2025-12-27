"""Text summarization module using Google Gemini API."""

import os
import google.generativeai as genai
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Configure Gemini
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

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
