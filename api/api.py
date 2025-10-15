from fastapi import FastAPI, HTTPException, Depends, Header
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from typing import List, Optional
from langchain_ollama.llms import OllamaLLM
from langchain_core.prompts import ChatPromptTemplate
from animevector import retriever as anime_retriever
import uvicorn
import os
from datetime import datetime


app = FastAPI(
    title="Anime Recommendation API",
    description="AI-powered anime recommendation system using RAG and LLM",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize model
model = OllamaLLM(model="llama3.2", base_url="http://localhost:11434")

# Request/Response Models
class AnimeQuery(BaseModel):
    query: str = Field(..., description="User's anime preference or question", min_length=1, max_length=500)
    max_results: int = Field(5, description="Maximum number of anime results to return", ge=1, le=20)

class AnimeResult(BaseModel):
    title: str
    score: float
    episodes: str
    status: str
    year: str
    content: str
    rank: int

class AnimeRecommendationResponse(BaseModel):
    query: str
    ai_response: str
    anime_results: List[AnimeResult]
    total_results: int
    timestamp: str

class HealthResponse(BaseModel):
    status: str
    model: str
    timestamp: str

# Optional: Simple API key authentication
API_KEY = os.getenv("ANIME_API_KEY", "your-secret-api-key-here")

async def verify_api_key(x_api_key: str = Header(None)):
    """Verify API key from header"""
    if x_api_key != API_KEY:
        raise HTTPException(status_code=403, detail="Invalid API Key")
    return x_api_key

# Enhanced template for API responses
template = """
You are an expert anime consultant with deep knowledge of anime series, movies, and culture.

Based on the following anime information from our database:
{reviews}

User Question: {question}

Please provide a helpful, enthusiastic response that:
1. Directly addresses the user's question
2. Highlights the most relevant anime from the results
3. Explains why these recommendations match their preferences
4. Includes interesting details about the anime (genres, themes, quality)
5. Uses a friendly, conversational tone

Keep your response concise but informative (2-3 paragraphs maximum).
"""

prompt = ChatPromptTemplate.from_template(template)
chain = prompt | model

@app.get("/", response_model=dict)
async def root():
    """Root endpoint with API information"""
    return {
        "message": "Welcome to Anime Recommendation API",
        "version": "1.0.0",
        "endpoints": {
            "health": "/health",
            "recommend": "/api/v1/recommend (POST)",
            "docs": "/docs",
            "redoc": "/redoc"
        }
    }

@app.get("/health", response_model=HealthResponse)
async def health_check():
    """Health check endpoint"""
    return HealthResponse(
        status="healthy",
        model="llama3.2",
        timestamp=datetime.now().isoformat()
    )

@app.post("/api/v1/recommend", response_model=AnimeRecommendationResponse)
async def get_anime_recommendations(
    query: AnimeQuery,
    api_key: str = Depends(verify_api_key)  # Remove this line to disable auth
):
    """
    Get AI-powered anime recommendations based on user query
    
    - **query**: User's anime preferences or question
    - **max_results**: Number of anime results to return (1-20)
    """
    try:
        # Retrieve relevant anime
        anime_results = anime_retriever.invoke(query.query)
        
        # Limit results based on max_results parameter
        limited_results = anime_results[:query.max_results]
        
        # Generate AI response
        ai_response = chain.invoke({
            "reviews": limited_results,
            "question": query.query
        })
        
        # Format anime results
        formatted_results = []
        for i, doc in enumerate(limited_results, 1):
            formatted_results.append(AnimeResult(
                title=doc.metadata.get('title', 'Unknown'),
                score=doc.metadata.get('score', 0.0),
                episodes=str(doc.metadata.get('episodes', 'N/A')),
                status=doc.metadata.get('status', 'N/A'),
                year=str(doc.metadata.get('year', 'N/A')),
                content=doc.page_content.strip(),
                rank=i
            ))
        
        return AnimeRecommendationResponse(
            query=query.query,
            ai_response=ai_response,
            anime_results=formatted_results,
            total_results=len(formatted_results),
            timestamp=datetime.now().isoformat()
        )
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing request: {str(e)}")

@app.post("/api/v1/recommend-public", response_model=AnimeRecommendationResponse)
async def get_anime_recommendations_public(query: AnimeQuery):
    """
    Public endpoint without authentication (optional - remove if not needed)
    """
    try:
        anime_results = anime_retriever.invoke(query.query)
        limited_results = anime_results[:query.max_results]
        
        ai_response = chain.invoke({
            "reviews": limited_results,
            "question": query.query
        })
        
        formatted_results = []
        for i, doc in enumerate(limited_results, 1):
            formatted_results.append(AnimeResult(
                title=doc.metadata.get('title', 'Unknown'),
                score=doc.metadata.get('score', 0.0),
                episodes=str(doc.metadata.get('episodes', 'N/A')),
                status=doc.metadata.get('status', 'N/A'),
                year=str(doc.metadata.get('year', 'N/A')),
                content=doc.page_content.strip(),
                rank=i
            ))
        
        return AnimeRecommendationResponse(
            query=query.query,
            ai_response=ai_response,
            anime_results=formatted_results,
            total_results=len(formatted_results),
            timestamp=datetime.now().isoformat()
        )
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing request: {str(e)}")

if __name__ == "__main__":
    uvicorn.run(
        "api:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )
