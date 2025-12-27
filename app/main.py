"""Main application entry point."""

import sys
import uvicorn
from summarizer import TextSummarizer

def run_cli():
    """Run the text summarizer in CLI mode."""
    summarizer = TextSummarizer()
    
    # Example text to summarize
    sample_text = """
    The Internet of Things (IoT) refers to the growing network of physical devices, vehicles, 
    appliances, and other objects embedded with sensors, software, and network connectivity, 
    which enables these objects to collect, exchange, and act on data over the Internet without 
    human intervention. IoT is transforming various industries by enabling smarter homes, 
    factories, cities, and healthcare systems. However, security and privacy concerns remain 
    significant challenges in IoT deployment.
    """
    
    print("Original Text:")
    print(sample_text)
    print("\n" + "="*50 + "\n")
    
    summary = summarizer.summarize(sample_text)
    print("Summarized Text:")
    print(summary)

def run_api(host: str = "0.0.0.0", port: int = 8000):
    """Run the FastAPI server."""
    print(f"Starting LLM Text Summarizer API on {host}:{port}")
    print(f"Visit http://localhost:{port}/docs for interactive documentation")
    uvicorn.run("api:app", host=host, port=port, reload=True)

def main():
    """Main entry point with CLI options."""
    if len(sys.argv) > 1:
        if sys.argv[1] == "api":
            port = int(sys.argv[2]) if len(sys.argv) > 2 else 8000
            run_api(port=port)
        elif sys.argv[1] == "cli":
            run_cli()
        else:
            print("Usage:")
            print("  python main.py cli          - Run CLI mode")
            print("  python main.py api [port]   - Run API server (default port: 8000)")
    else:
        # Default to CLI mode
        run_cli()

if __name__ == "__main__":
    main()
