import asyncio
from jikan4snek import Jikan4SNEK
from langchain_ollama import OllamaEmbeddings
from langchain_chroma import Chroma
from langchain_core.documents import Document
import os
import pandas as pd

async def fetch_anime_data():
    """Fetch anime data from Jikan API"""
    jikan = Jikan4SNEK(
        api="https://api.jikan.moe/v4",
        ua={
            "User-Agent": "jikan4snek/current_version",
            "From": "hey@scathach.id",
        },
        sqlite_backend="jikan4snek_cache/anime_cache",
        expire_cache=60,  # 1 hour
        debug=False
    )
    
    # Search for popular anime - you can modify the search query
    search_results = await jikan.search("").anime()
    
    anime_data = []
    for anime in search_results['data'][:50]:  # Limit to first 50 results
        # Extract relevant information
        anime_info = {
            "title": anime.get("title"),
            "synopsis": anime.get('synopsis', 'No synopsis available'),
            "score": anime.get('score', 'N/A'),
            "episodes": anime.get('episodes', 'N/A'),
            "genres": ", ".join([genre['name'] for genre in anime.get('genres', [])]),
            "status": anime.get('status', 'N/A'),
            "year": anime.get('year', 'N/A'),
            "studios": ", ".join([studio['name'] for studio in anime.get('studios', [])])
        }
        anime_data.append(anime_info)
    
    return anime_data

def create_anime_dataframe(anime_data):
    """Convert anime data to DataFrame"""
    return pd.DataFrame(anime_data)

async def main():
    # Fetch anime data from API
    print("Fetching anime data from Jikan API...")
    anime_data = await fetch_anime_data()
    
    # Convert to DataFrame
    df = create_anime_dataframe(anime_data)
    print(f"Fetched {len(df)} anime entries")
    
    # Setup embeddings - choose one based on your environment
    # For deployment:
    # embeddings = OllamaEmbeddings(model="mxbai-embed-large", base_url="http://ollama:11434")
    
    # For local deployment:
    embeddings = OllamaEmbeddings(model="mxbai-embed-large", base_url="http://localhost:11434")
    
    # Vector database setup
    db_location = "./chroma_anime_db"
    add_documents = not os.path.exists(db_location)
    
    vector_store = Chroma(
        collection_name="anime_data",
        embedding_function=embeddings,
        persist_directory=db_location
    )
    
    if add_documents:
        documents = []
        ids = []
        
        for i, row in df.iterrows():
            # Create document content from anime information
            # You can customize what fields to include
            page_content = f"""
            Title: {row['title']}
            Synopsis: {row['synopsis']}
            Genres: {row['genres']}
            Studios: {row['studios']}
            """
            
            doc = Document(
                page_content=page_content,
                metadata={
                    "score": row["score"],
                    "episodes": row["episodes"],
                    "status": row["status"],
                    "year": row["year"],
                    "title": row["title"]  # Include title in metadata for easy access
                },
                id=str(i)
            )
            documents.append(doc)
            ids.append(str(i))
        
        print("Creating embeddings and storing in vector database...")
        vector_store.add_documents(documents=documents, ids=ids)
        print("Data successfully embedded and stored!")
    
    # Create retriever for searching
    retriever = vector_store.as_retriever(
        search_kwargs={"k": 5}
    )
    
    # Test the retriever
    print("\nTesting search functionality...")
    test_queries = [
        "action adventure anime",
        "romantic comedy",
        "psychological thriller",
        "sci-fi mecha",
        "slice of life"
    ]
    
    for query in test_queries:
        print(f"\nSearching for: '{query}'")
        results = retriever.invoke(query)
        
        print(f"Top {len(results)} results:")
        for i, doc in enumerate(results):
            print(f"{i+1}. {doc.metadata['title']} (Score: {doc.metadata['score']})")
            # Uncomment to see more details
            # print(f"   Genres: {doc.metadata.get('genres', 'N/A')}")
            # print(f"   Preview: {doc.page_content[:100]}...")
    
    return retriever, df

# Run the main function
if __name__ == "__main__":
    retriever, anime_df = asyncio.run(main())