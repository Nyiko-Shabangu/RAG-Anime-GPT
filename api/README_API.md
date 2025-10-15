# Anime Recommendation API

AI-powered anime recommendation system using RAG (Retrieval-Augmented Generation) and LLM.

## 🚀 Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Start the API Server

```bash
python api.py
```

The API will be available at `http://localhost:8000`

### 3. Access Documentation

- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## 📡 API Endpoints

### Health Check
```http
GET /health
```

**Response:**
```json
{
  "status": "healthy",
  "model": "llama3.2",
  "timestamp": "2024-03-20T10:30:00"
}
```

### Get Recommendations (Authenticated)
```http
POST /api/v1/recommend
Content-Type: application/json
X-API-Key: your-secret-api-key-here

{
  "query": "action anime with great animation",
  "max_results": 5
}
```

### Get Recommendations (Public)
```http
POST /api/v1/recommend-public
Content-Type: application/json

{
  "query": "romantic comedy anime",
  "max_results": 5
}
```

**Response:**
```json
{
  "query": "action anime with great animation",
  "ai_response": "Based on your preferences...",
  "anime_results": [
    {
      "title": "Attack on Titan",
      "score": 8.5,
      "episodes": "75",
      "status": "Finished",
      "year": "2013",
      "content": "...",
      "rank": 1
    }
  ],
  "total_results": 5,
  "timestamp": "2024-03-20T10:30:00"
}
```

## 🔐 Authentication

Set your API key as an environment variable:

```bash
export ANIME_API_KEY=your-secret-key
```

Or modify it in `api.py`:
```python
API_KEY = "your-secret-api-key-here"
```

To disable authentication, remove the `api_key: str = Depends(verify_api_key)` parameter from endpoints.

## 🐍 Python Client Example

```python
import requests

API_URL = "http://localhost:8000"
API_KEY = "your-secret-api-key-here"

headers = {
    "X-API-Key": API_KEY,
    "Content-Type": "application/json"
}

payload = {
    "query": "psychological thriller anime",
    "max_results": 5
}

response = requests.post(
    f"{API_URL}/api/v1/recommend",
    headers=headers,
    json=payload
)

print(response.json())
```

## 🌐 JavaScript/Node.js Example

```javascript
const axios = require('axios');

const API_URL = 'http://localhost:8000';
const API_KEY = 'your-secret-api-key-here';

async function getRecommendations(query, maxResults = 5) {
  try {
    const response = await axios.post(
      `${API_URL}/api/v1/recommend`,
      {
        query: query,
        max_results: maxResults
      },
      {
        headers: {
          'X-API-Key': API_KEY,
          'Content-Type': 'application/json'
        }
      }
    );
    
    console.log(response.data);
  } catch (error) {
    console.error('Error:', error.message);
  }
}

getRecommendations('slice of life anime');
```

## 🐳 Docker Deployment

```dockerfile
FROM python:3.10-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8000

CMD ["uvicorn", "api:app", "--host", "0.0.0.0", "--port", "8000"]
```

Build and run:
```bash
docker build -t anime-api .
docker run -p 8000:8000 anime-api
```

## 📝 Rate Limiting (Optional)

To add rate limiting, install:
```bash
pip install slowapi
```

Add to `api.py`:
```python
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.util import get_remote_address

limiter = Limiter(key_func=get_remote_address)
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

@app.post("/api/v1/recommend")
@limiter.limit("10/minute")
async def get_anime_recommendations(...):
    ...
```

## 🔒 Security Best Practices

1. **Use HTTPS in production**
2. **Set strong API keys**
3. **Implement rate limiting**
4. **Validate input data**
5. **Use environment variables for secrets**
6. **Enable CORS only for trusted origins**

## 📊 Monitoring

Add logging:
```python
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

@app.post("/api/v1/recommend")
async def get_anime_recommendations(...):
    logger.info(f"Received query: {query.query}")
    # ...
```
