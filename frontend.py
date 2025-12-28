"""Streamlit frontend for LLM Text Summarizer."""

import streamlit as st
import requests

# Backend API URL
API_URL = "http://localhost:8000/summarize"

# Page configuration
st.set_page_config(
    page_title="LLM Text Summarizer",
    page_icon="📝",
    layout="centered"
)

# Header
st.title("📝 LLM Text Summarizer")
st.write("Summarize long text using Google Gemini AI")

# Sidebar with info
with st.sidebar:
    st.header("ℹ️ About")
    st.info(
        "This app uses Google Gemini 1.5 Flash to generate "
        "concise summaries of your text."
    )
    st.header("⚙️ How to Use")
    st.markdown("""
    1. Paste your text in the text area
    2. Click **Summarize**
    3. Get your AI-generated summary!
    """)
    st.header("🔗 API Status")
    try:
        health_response = requests.get("http://localhost:8000/health", timeout=2)
        if health_response.status_code == 200:
            st.success("✅ API Connected")
        else:
            st.error("❌ API Not Responding")
    except:
        st.error("❌ API Offline")

# Main content area
st.markdown("---")

# Text input
text = st.text_area(
    "Paste your text here:",
    height=250,
    placeholder="Enter or paste long text to summarize...",
    help="Maximum 50,000 characters"
)

# Character count
if text:
    char_count = len(text)
    st.caption(f"Characters: {char_count:,}")

# Summarize button
col1, col2, col3 = st.columns([1, 1, 1])
with col2:
    summarize_btn = st.button("🚀 Summarize", type="primary", use_container_width=True)

if summarize_btn:
    if text.strip() == "":
        st.warning("⚠️ Please enter some text to summarize.")
    else:
        with st.spinner("🔄 Summarizing with AI..."):
            try:
                response = requests.post(
                    API_URL,
                    json={"text": text},
                    timeout=30
                )

                if response.status_code == 200:
                    result = response.json()
                    summary = result["summary"]
                    original_length = result["original_length"]
                    summary_length = result["summary_length"]
                    
                    # Display summary
                    st.markdown("---")
                    st.subheader("📌 Summary")
                    st.success(summary)
                    
                    # Display statistics
                    st.markdown("---")
                    st.subheader("📊 Statistics")
                    col1, col2, col3 = st.columns(3)
                    with col1:
                        st.metric("Original Length", f"{original_length:,}")
                    with col2:
                        st.metric("Summary Length", f"{summary_length:,}")
                    with col3:
                        reduction = round((1 - summary_length/original_length) * 100, 1)
                        st.metric("Reduction", f"{reduction}%")
                        
                else:
                    error_detail = response.json().get("detail", "Unknown error")
                    st.error(f"❌ Failed to summarize: {error_detail}")

            except requests.exceptions.Timeout:
                st.error("❌ Request timed out. The text might be too long or the API is slow.")
            except requests.exceptions.ConnectionError:
                st.error("❌ Cannot connect to API. Make sure the backend is running on http://localhost:8000")
            except Exception as e:
                st.error(f"❌ Error: {str(e)}")

# Footer
st.markdown("---")
st.caption("Powered by Google Gemini 1.5 Flash | Built with Streamlit")
