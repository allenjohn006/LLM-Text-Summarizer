"""Text summarization module using OpenRouter API."""

import os
import requests
from dotenv import load_dotenv, find_dotenv


def _load_openrouter_key() -> str:
    """Load OPENROUTER_API_KEY from .env file."""
    env_path = find_dotenv()
    load_dotenv(env_path)
    
    openrouter_key = os.getenv("OPENROUTER_API_KEY", "").strip()
    
    if not openrouter_key:
        raise RuntimeError("OPENROUTER_API_KEY is missing. Set it in the .env file.")
    
    print(f"✅ OpenRouter API key loaded: {openrouter_key[:4]}...{openrouter_key[-4:]}")
    return openrouter_key


openrouter_key = _load_openrouter_key()


class TextSummarizer:
    """A class for summarizing text using OpenRouter API."""
    
    def __init__(self):
        """Initialize the TextSummarizer with OpenRouter."""
        self.openrouter_key = openrouter_key
    
    def summarize(self, text: str) -> str:
        """
        Summarize the given text using OpenRouter API.
        
        Args:
            text: The text to summarize
            
        Returns:
            The summarized text
        """
        try:
            headers = {
                "Authorization": f"Bearer {self.openrouter_key}",
                "Content-Type": "application/json",
            }
            
            payload = {
                "model": "google/gemma-3-4b-it",
                "messages": [
                    {
                        "role": "user",
                        "content": f"Summarize the following text clearly and concisely:\n\n{text}"
                    }
                ]
            }
            
            response = requests.post(
                "https://openrouter.ai/api/v1/chat/completions",
                headers=headers,
                json=payload,
                timeout=30
            )
            
            if response.status_code == 200:
                result = response.json()
                return result["choices"][0]["message"]["content"].strip()
            else:
                error_msg = response.json().get("error", {}).get("message", response.text)
                raise RuntimeError(f"OpenRouter error {response.status_code}: {error_msg}")
                
        except requests.exceptions.Timeout:
            raise RuntimeError("OpenRouter request timeout. Please try again.")
        except Exception as e:
            raise RuntimeError(f"OpenRouter failed: {e}")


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