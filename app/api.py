"""FastAPI backend for LLM Text Summarizer."""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from summarizer import summarize_text

# Initialize FastAPI app
app = FastAPI(
    title="LLM Text Summarizer API",
    description="A RESTful API for summarizing text using Google Gemini",
    version="1.0.0"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Pydantic models
class TextInput(BaseModel):
    """Model for text input."""
    text: str = Field(..., min_length=1, max_length=50000, description="Text to summarize")

class SummaryResponse(BaseModel):
    """Model for summary response."""
    summary: str = Field(..., description="Summarized text")
    original_length: int = Field(..., description="Length of original text")
    summary_length: int = Field(..., description="Length of summarized text")

# Routes
@app.get("/", tags=["Health"])
def home():
    """Health check endpoint."""
    return {
        "message": "LLM Text Summarizer API is running",
        "status": "active",
        "version": "1.0.0"
    }

@app.get("/health", tags=["Health"])
def health_check():
    """Detailed health check endpoint."""
    return {
        "status": "healthy",
        "service": "LLM Text Summarizer"
    }

@app.post("/summarize", response_model=SummaryResponse, tags=["Summarization"])
def summarize(data: TextInput):
    """
    Summarize the provided text using Google Gemini API.
    
    Args:
        data: TextInput containing the text to summarize
        
    Returns:
        SummaryResponse with the summary and metadata
        
    Raises:
        HTTPException: If summarization fails
    """
    try:
        if not data.text.strip():
            raise HTTPException(status_code=400, detail="Text cannot be empty")
        
        summary = summarize_text(data.text)
        
        return SummaryResponse(
            summary=summary,
            original_length=len(data.text),
            summary_length=len(summary)
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error during summarization: {str(e)}")

@app.post("/batch-summarize", tags=["Summarization"])
def batch_summarize(texts: list[TextInput]):
    """
    Summarize multiple texts at once.
    
    Args:
        texts: List of TextInput objects
        
    Returns:
        List of summaries with metadata
    """
    try:
        results = []
        for item in texts:
            if not item.text.strip():
                results.append({"error": "Text cannot be empty"})
                continue
            
            summary = summarize_text(item.text)
            results.append({
                "summary": summary,
                "original_length": len(item.text),
                "summary_length": len(summary)
            })
        
        return {"results": results, "total": len(results)}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error during batch summarization: {str(e)}")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
