import requests
import json

# API Configuration
API_URL = "http://localhost:8000"
API_KEY = "your-secret-api-key-here"  # Match the key in api.py

def get_anime_recommendations(query: str, max_results: int = 5):
    """
    Get anime recommendations from the API
    """
    endpoint = f"{API_URL}/api/v1/recommend"
    
    headers = {
        "X-API-Key": API_KEY,
        "Content-Type": "application/json"
    }
    
    payload = {
        "query": query,
        "max_results": max_results
    }
    
    try:
        response = requests.post(endpoint, headers=headers, json=payload)
        response.raise_for_status()
        return response.json()
    
    except requests.exceptions.RequestException as e:
        print(f"Error: {e}")
        return None

def get_public_recommendations(query: str, max_results: int = 5):
    """
    Get anime recommendations from public endpoint (no auth required)
    """
    endpoint = f"{API_URL}/api/v1/recommend-public"
    
    payload = {
        "query": query,
        "max_results": max_results
    }
    
    try:
        response = requests.post(endpoint, json=payload)
        response.raise_for_status()
        return response.json()
    
    except requests.exceptions.RequestException as e:
        print(f"Error: {e}")
        return None

def check_health():
    """Check API health status"""
    response = requests.get(f"{API_URL}/health")
    return response.json()

# Example usage
if __name__ == "__main__":
    # Check API health
    print("Checking API health...")
    health = check_health()
    print(json.dumps(health, indent=2))
    print("\n" + "="*50 + "\n")
    
    # Get recommendations
    query = "action anime with great animation"
    print(f"Query: {query}\n")
    
    result = get_anime_recommendations(query, max_results=5)
    
    if result:
        print(f"AI Response:\n{result['ai_response']}\n")
        print(f"\nTop {result['total_results']} Anime Recommendations:")
        print("="*50)
        
        for anime in result['anime_results']:
            print(f"\n{anime['rank']}. {anime['title']}")
            print(f"   Score: {anime['score']} | Episodes: {anime['episodes']}")
            print(f"   Status: {anime['status']} | Year: {anime['year']}")
