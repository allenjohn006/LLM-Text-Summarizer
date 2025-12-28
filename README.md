# 🚀 LLM Text Summarizer

**A Production-Ready AI Text Summarization System using OpenRouter, FastAPI, and Streamlit**

![Python](https://img.shields.io/badge/Python-3.8+-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-0.127+-green)
![Streamlit](https://img.shields.io/badge/Streamlit-Latest-red)
![OpenRouter](https://img.shields.io/badge/OpenRouter-LLM_API-orange)

---

## 📌 Project Overview

**LLM Text Summarizer** is a summarization tool designed to generate abstractive text summaries using state-of-the-art Large Language Models via the OpenRouter API. 

The features of this system includes :
- **Modular architecture** with clean separation of concerns
- **RESTful API design** with automatic interactive documentation
- **Responsive web UI** with real-time feedback
- **Secure credential management** using environment variables
- **Scalable LLM integration** supporting multiple model providers
- **Comprehensive error handling** and user feedback

### Target Use Cases
- Content aggregation and research assistance
- Document summarization for compliance and review
- Rapid information extraction from long documents
- Enterprise knowledge management systems
- Educational content condensing

---

## ✨ Key Features

✅ **Abstractive Summarization** - Context-aware summaries using advanced LLM models  
✅ **Multi-Model Support** - Flexible OpenRouter API integration (switch models instantly)  
✅ **RESTful Backend** - FastAPI with auto-generated Swagger UI documentation  
✅ **Interactive Web UI** - Intuitive Streamlit interface with real-time statistics  
✅ **Batch Processing** - Summarize multiple texts simultaneously via API  
✅ **Secure Configuration** - Environment-based API key management  
✅ **Production-Ready** - Error handling, validation, and comprehensive logging  
✅ **Scalable Architecture** - Easily extendable for additional features or LLM providers  

---

## 🛠️ Technology Stack

| Component | Technology |
|-----------|-----------|
| **Backend Framework** | FastAPI 0.127+ |
| **Frontend Framework** | Streamlit |
| **Language** | Python 3.8+ |
| **LLM Provider** | OpenRouter API |
| **HTTP Client** | Requests |
| **Server** | Uvicorn |
| **Configuration** | Python-dotenv |
| **APIs** | RESTful with OpenAPI/Swagger |

---

## 🏗️ Architecture

### System Design

```
┌─────────────────────────────────────────────────────────────┐
│                    USER (Browser)                            │
└────────────────────┬────────────────────────────────────────┘
                     │
                     │ HTTP/REST
                     ↓
         ┌───────────────────────────┐
         │  Streamlit Frontend       │
         │  - Text Input             │
         │  - Stats Display          │
         │  - Error Handling         │
         └────────────┬──────────────┘
                      │
                      │ JSON Requests
                      ↓
         ┌──────────────────────────────────┐
         │      FastAPI Backend             │
         │  ├─ /summarize (POST)            │
         │  ├─ /batch-summarize (POST)      │
         │  ├─ / (GET - Health)             │
         │  └─ /health (GET - Status)       │
         └────────────┬─────────────────────┘
                      │
                      │ HTTPS API
                      ↓
         ┌──────────────────────────────────┐
         │      OpenRouter LLM API          │
         │  - Model Selection               │
         │  - Context Processing            │
         │  - Response Generation           │
         └──────────────────────────────────┘
```

### Data Flow

1. User pastes text in Streamlit UI
2. Frontend validates input and sends HTTP POST to backend
3. Backend constructs optimized prompt for LLM
4. OpenRouter API processes request with specified model
5. Response parsed and formatted by backend
6. Summary + metadata returned to frontend
7. UI displays summary with character reduction statistics

---

## 📂 Project Structure

```
LLM_Text_Summarizer/
│
├── app/
│   ├── main.py              # CLI launcher + API server entry point
│   ├── api.py               # FastAPI routes & Pydantic models
│   └── summarizer.py        # OpenRouter integration & OpenRouter logic
│
├── frontend.py              # Streamlit interactive UI
├── .env                     # Environment configuration (API keys)
├── .gitignore               # Git exclusions
├── requirements.txt         # Python dependencies
└── README.md               # Project documentation
```

### Key Files Explained

| File | Purpose |
|------|---------|
| `app/main.py` | Dual-mode launcher (CLI + API server) |
| `app/api.py` | FastAPI application with REST endpoints |
| `app/summarizer.py` | OpenRouter API client & summarization logic |
| `frontend.py` | Streamlit web interface |
| `.env` | Sensitive configuration (not in git) |

---

## 🚀 Getting Started

### Prerequisites
- Python 3.8 or higher
- OpenRouter API key ([Get one free here](https://openrouter.ai))
- pip or conda package manager

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/allenjohn006/LLM-Text-Summarizer.git
   cd LLM-Text-Summarizer
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure API key**
   ```bash
   # Create .env file in project root
   echo "OPENROUTER_API_KEY=your_api_key_here" > .env
   ```

### Running the Application

**Terminal 1 - Start Backend API:**
```bash
python app/main.py api
# API will start on http://localhost:8000
# Swagger UI available at http://localhost:8000/docs
```

**Terminal 2 - Start Frontend:**
```bash
streamlit run frontend.py
# Frontend will open at http://localhost:8501
```

---
## 🔐 Security & Best Practices

✅ **API Key Management**
- Never commit `.env` file to git
- Use environment variables for sensitive data
- `.gitignore` configured to exclude credentials

✅ **Input Validation**
- Pydantic models validate all inputs
- Character limits enforced (max 50,000 chars)
- Empty input detection and user feedback

✅ **Error Handling**
- Comprehensive try-catch blocks
- Meaningful error messages for debugging
- Connection and timeout error management

✅ **CORS Support**
- Enabled for local development
- Configurable for production deployment

---

## 📈 Performance & Scalability

### Current Performance
- **Summarization Time:** ~2-10 seconds (depends on text length & model)
- **Max Input Size:** 50,000 characters
- **Concurrent Requests:** Limited by OpenRouter API rate limits

### Scalability Roadmap
- [ ] Implement request caching (Redis)
- [ ] Add request queuing for high-traffic scenarios
- [ ] Database integration for summarization history
- [ ] Multi-region deployment with load balancing
- [ ] WebSocket support for real-time streaming
- [ ] Model selection dropdown in frontend

---

## 🔮 Future Enhancements

### Planned Features
1. **Multiple LLM Model Selection** - Let users choose from various OpenRouter models
2. **Summarization History** - Database integration to store and retrieve past summaries
3. **Export Functionality** - Download summaries as PDF/DOCX
4. **Advanced Analytics** - Track summarization metrics and patterns
5. **User Accounts** - Authentication and personalized experience
6. **API Rate Limiting** - Prevent abuse and manage costs
7. **Batch File Processing** - Upload documents for bulk summarization
8. **Custom Prompts** - User-defined summarization instructions

---

## 🧪 Testing & Validation

### Manual Testing
Streamlit UI includes built-in API status checker and comprehensive error messages.

### Sample Test Text
```
Renewable energy is transforming the global power landscape by reducing 
dependence on fossil fuels and lowering greenhouse gas emissions. Solar and 
wind technologies have become more affordable, leading to widespread adoption 
in both developed and emerging markets...
```

---



