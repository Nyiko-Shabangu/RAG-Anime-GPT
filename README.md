# 🎌 Anime Discovery AI - RAG-Powered Recommendation System

[![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![LangChain](https://img.shields.io/badge/LangChain-Latest-green.svg)](https://python.langchain.com/)
[![FastAPI](https://img.shields.io/badge/FastAPI-Latest-009688.svg)](https://fastapi.tiangolo.com/)
[![Streamlit](https://img.shields.io/badge/Streamlit-Latest-FF4B4B.svg)](https://streamlit.io/)

> **An intelligent anime recommendation system leveraging Retrieval-Augmented Generation (RAG), Large Language Models (LLM), and vector databases to provide personalized anime suggestions.**

## 📋 Table of Contents
- [Overview](#overview)
- [Screenshot](#screenshot)
- [Key Features](#key-features)
- [Technical Stack](#technical-stack)
- [Architecture](#architecture)
- [Project Structure](#project-structure)
- [Installation & Setup](#installation--setup)
- [Usage Examples](#usage-examples)
- [API Documentation](#api-documentation)
- [Technical Highlights](#technical-highlights)
- [Screenshots](#screenshots)
- [Future Enhancements](#future-enhancements)
- [Contact](#contact)

## 🎯 Overview

This project demonstrates advanced AI engineering skills by implementing a complete RAG (Retrieval-Augmented Generation) pipeline for anime recommendations. The system combines:

- **Vector Database**: ChromaDB for efficient semantic search
- **Large Language Model**: Ollama (llama3.2) for natural language understanding
- **Modern UI/UX**: Streamlit-based interactive web application
- **REST API**: FastAPI-powered API for integration with external applications
- **Real-time Data**: Integration with Jikan API for up-to-date anime information

### What Makes This Special?

✨ **Production-Ready**: Includes both web UI and REST API endpoints  
✨ **Scalable Architecture**: Modular design supporting easy deployment  
✨ **Advanced RAG**: Implements retrieval-augmented generation for context-aware responses  
✨ **Real-time Processing**: Asynchronous data fetching and processing  
✨ **User-Centric Design**: Modern, gradient-based UI with excellent UX

## 📸 Screenshot

<img width="1909" height="867" alt="image" src="https://github.com/user-attachments/assets/da1a2d82-ff75-4382-bd14-0914055eec16" />
<img width="1915" height="879" alt="image" src="https://github.com/user-attachments/assets/8bee3588-31c4-45a3-a833-4171784d1bb5" />




## 🚀 Key Features

### 1. **Intelligent Recommendations**
- Semantic search using vector embeddings (mxbai-embed-large)
- Context-aware AI responses using LLM
- Top-K retrieval for relevant anime suggestions

### 2. **Interactive Web Interface**
- Modern gradient design with custom CSS
- Real-time search with loading states
- Expandable anime cards with detailed information
- Chat history tracking
- Pre-populated example queries
- Responsive design

### 3. **RESTful API**
- FastAPI-powered endpoints
- Built-in API authentication
- Automatic API documentation (Swagger/ReDoc)
- CORS support for web applications
- Rate limiting ready
- Structured JSON responses

### 4. **Data Processing Pipeline**
- Async data fetching from Jikan API
- Automated embedding generation
- Persistent vector storage
- Metadata enrichment (score, episodes, status, year)

## 🛠 Technical Stack

### Core Technologies
```
🐍 Python 3.10+           - Primary language
🦜 LangChain             - LLM orchestration framework
🤖 Ollama                - Local LLM deployment
📊 ChromaDB              - Vector database
🚀 FastAPI               - REST API framework
🎨 Streamlit             - Web UI framework
```

### Libraries & Frameworks
```python
# AI/ML Stack
- langchain-ollama       # LLM integration
- langchain-chroma       # Vector store
- langchain-core         # Core components

# API & Web
- fastapi                # REST API
- streamlit              # Web interface
- uvicorn                # ASGI server
- pydantic               # Data validation

# Data Processing
- pandas                 # Data manipulation
- jikan4snek            # Anime API client
- asyncio                # Async operations
```

## 🏗 Architecture

### System Flow Diagram
```
┌─────────────────┐
│   Jikan API     │
│  (Anime Data)   │
└────────┬────────┘
         │
         ▼
┌─────────────────────┐
│  Data Processor     │
│  (animevector.py)   │
│                     │
│  • Fetch anime data │
│  • Create documents │
│  • Generate vectors │
└──────────┬──────────┘
           │
           ▼
┌──────────────────────┐
│   ChromaDB           │
│  (Vector Storage)    │
│                      │
│  • Embeddings        │
│  • Metadata          │
│  • Semantic search   │
└──────────┬───────────┘
           │
           ▼
┌──────────────────────────────┐
│      Retrieval Layer         │
│                              │
│  • Similarity search (Top-K) │
│  • Context extraction        │
└──────┬───────────────────────┘
       │
       ▼
┌──────────────────────────────┐
│    LLM (Ollama/llama3.2)     │
│                              │
│  • Context understanding     │
│  • Response generation       │
│  • Personalization          │
└──────┬───────────────────────┘
       │
       ▼
┌──────────────────────────────┐
│      User Interfaces         │
│                              │
│  ┌────────────┐ ┌─────────┐ │
│  │ Streamlit  │ │  API    │ │
│  │   Web UI   │ │ (REST)  │ │
│  └────────────┘ └─────────┘ │
└──────────────────────────────┘
```

### RAG Pipeline
```
User Query → Embedding → Vector Search → Context Retrieval → 
LLM Processing → Personalized Response
```

## 📁 Project Structure

```
Langchain Rag/
│
├── 📄 main.py                          # Streamlit web application
├── 📄 animevector.py                   # Vector database & data pipeline
├── 📄 api.py                           # FastAPI REST API
├── 📄 api_client_example.py            # API usage examples
├── 📄 vector.py                        # Restaurant reviews (legacy)
│
├── 📊 realistic_restaurant_reviews.csv # Sample data (legacy)
│
├── 📚 Documentation
│   ├── README.md                       # This file
│   └── README_API.md                   # API documentation
│
├── 🗄️ Databases
│   ├── chroma_anime_db/               # Vector database storage
│   └── jikan4snek_cache/              # API cache
│
└── 📦 Dependencies
    └── requirements.txt                # Python packages
```

## 💻 Installation & Setup

### Prerequisites
- Python 3.10 or higher
- [Ollama](https://ollama.ai/) installed locally
- 8GB+ RAM recommended

### Step 1: Clone Repository
```bash
git clone <repository-url>
cd "Langchain Rag"
```

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 3: Install Ollama Models
```bash
# Install LLM model
ollama pull llama3.2

# Install embedding model
ollama pull mxbai-embed-large
```

### Step 4: Initialize Vector Database
```bash
python animevector.py
```

### Step 5: Launch Application

**Web Interface:**
```bash
streamlit run main.py
```
Access at: `http://localhost:8501`

**API Server:**
```bash
python api.py
```
Access at: `http://localhost:8000`
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## 📖 Usage Examples

### Web Interface
1. Open `http://localhost:8501`
2. Enter query: *"action anime with great animation"*
3. Click **🔍 Search**
4. View AI recommendations and anime details

### API Usage (Python)
```python
import requests

response = requests.post(
    "http://localhost:8000/api/v1/recommend",
    headers={"X-API-Key": "your-api-key"},
    json={
        "query": "psychological thriller anime",
        "max_results": 5
    }
)

print(response.json())
```

### API Usage (cURL)
```bash
curl -X POST "http://localhost:8000/api/v1/recommend" \
  -H "X-API-Key: your-api-key" \
  -H "Content-Type: application/json" \
  -d '{
    "query": "romantic comedy anime",
    "max_results": 5
  }'
```

## 📚 API Documentation

### Endpoints

#### `POST /api/v1/recommend`
Get AI-powered anime recommendations

**Request:**
```json
{
  "query": "action anime with great animation",
  "max_results": 5
}
```

**Response:**
```json
{
  "query": "action anime with great animation",
  "ai_response": "Based on your preferences for action anime...",
  "anime_results": [
    {
      "title": "Attack on Titan",
      "score": 8.54,
      "episodes": "75",
      "status": "Finished Airing",
      "year": "2013",
      "content": "...",
      "rank": 1
    }
  ],
  "total_results": 5,
  "timestamp": "2024-03-20T10:30:00"
}
```

#### `GET /health`
Health check endpoint

**Response:**
```json
{
  "status": "healthy",
  "model": "llama3.2",
  "timestamp": "2024-03-20T10:30:00"
}
```

## 🔥 Technical Highlights

### 1. **Advanced RAG Implementation**
- **Semantic Search**: Uses vector embeddings for context-aware retrieval
- **Dynamic Context**: Retrieves top-K relevant documents per query
- **Prompt Engineering**: Optimized templates for accurate LLM responses

### 2. **Async Architecture**
```python
# Asynchronous data fetching
async def fetch_anime_data():
    jikan = Jikan4SNEK(...)
    search_results = await jikan.search("").anime()
    # Process 50+ anime entries concurrently
```

### 3. **Vector Database Optimization**
- Persistent storage with ChromaDB
- Efficient similarity search with cosine distance
- Metadata filtering capabilities
- Automatic embedding generation

### 4. **Modern UI/UX Design**
- Gradient-based visual design
- Session state management
- Chat history tracking
- Responsive layout
- Loading states & error handling

### 5. **Production-Ready API**
- Pydantic models for data validation
- API key authentication
- CORS configuration
- Comprehensive error handling
- Auto-generated documentation

### 6. **Code Quality**
- Modular architecture
- Type hints throughout
- Comprehensive documentation
- Error handling & logging
- Environment-based configuration

## 🎨 Screenshots

### Web Interface
```
┌─────────────────────────────────────────────┐
│  🎌 Anime Discovery AI                      │
│  Discover your next favorite anime          │
│                                             │
│  [Search: "action anime with animation"]    │
│                                             │
│  🤖 AI Recommendation                       │
│  ┌─────────────────────────────────────┐   │
│  │ Based on your interest in action... │   │
│  └─────────────────────────────────────┘   │
│                                             │
│  📺 Top Matching Anime                      │
│  ▼ #1 - Attack on Titan                     │
│     Score: 8.54 | Episodes: 75              │
│  ▶ #2 - Demon Slayer                        │
│  ▶ #3 - Jujutsu Kaisen                      │
└─────────────────────────────────────────────┘
```

### API Documentation (Swagger)
- Interactive API testing interface
- Request/response schemas
- Authentication examples
- Code generation in multiple languages

## 🚀 Future Enhancements

### Planned Features
- [ ] User authentication & personalized recommendations
- [ ] Watchlist tracking
- [ ] Multi-modal search (text + image)
- [ ] Recommendation explanations (explainable AI)
- [ ] A/B testing framework
- [ ] Advanced filtering (genre, year, studio)
- [ ] Social features (ratings, reviews)
- [ ] Multi-language support

### Technical Improvements
- [ ] Redis caching layer
- [ ] Kubernetes deployment
- [ ] GraphQL API
- [ ] Monitoring & analytics (Prometheus/Grafana)
- [ ] CI/CD pipeline
- [ ] Load balancing
- [ ] Database replication

## 🎓 Skills Demonstrated

### AI/ML Engineering
✅ Retrieval-Augmented Generation (RAG)  
✅ Vector embeddings & similarity search  
✅ Large Language Model integration  
✅ Prompt engineering  
✅ Semantic search optimization  

### Backend Development
✅ RESTful API design (FastAPI)  
✅ Asynchronous programming (asyncio)  
✅ Database design (ChromaDB)  
✅ API authentication & security  
✅ Data validation (Pydantic)  
 

### Software Engineering
✅ Modular architecture  
✅ Clean code principles  
✅ Documentation  
✅ Error handling  
✅ Testing strategies  
✅ Version control ready  



### 📄 License
This project is available for portfolio and demonstration purposes.

### 🙏 Acknowledgments
- [Ollama](https://ollama.ai/) - Local LLM deployment
- [LangChain](https://python.langchain.com/) - LLM framework
- [Jikan API](https://jikan.moe/) - Anime data source
- [ChromaDB](https://www.trychroma.com/) - Vector database

---
