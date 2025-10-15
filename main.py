from langchain_ollama.llms import OllamaLLM
from langchain_core.prompts import ChatPromptTemplate
import asyncio
from animevector import main as get_anime_retriever

anime_retriever, _ = asyncio.run(get_anime_retriever())
import streamlit as st

#for deployingment
#model = OllamaLLM(model="llama3.2", base_url="http://ollama:11434")

#for local deployment
model = OllamaLLM(model="llama3.2", base_url="http://localhost:11434")

# Configuration
st.set_page_config(
    page_title="Anime Discovery AI",
    page_icon="🎌",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
    <style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
        margin-bottom: 0.5rem;
    }
    .sub-header {
        text-align: center;
        color: #666;
        margin-bottom: 2rem;
    }
    .anime-card {
        background: #f8f9fa;
        border-radius: 10px;
        padding: 1rem;
        margin: 0.5rem 0;
        border-left: 4px solid #667eea;
    }
    .score-badge {
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 0.25rem 0.75rem;
        border-radius: 15px;
        font-weight: bold;
        display: inline-block;
    }
    .stButton>button {
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        color: white;
        border-radius: 25px;
        padding: 0.5rem 2rem;
        font-weight: bold;
        border: none;
        width: 100%;
    }
    .stButton>button:hover {
        background: linear-gradient(90deg, #764ba2 0%, #667eea 100%);
    }
    </style>
""", unsafe_allow_html=True)

# Sidebar with info and examples
with st.sidebar:
    st.markdown("### 🎌 About")
    st.info("This AI-powered chatbot helps you discover anime based on your preferences using advanced RAG technology.")
    
    st.markdown("### 💡 Example Queries")
    example_queries = [
        "Recommend action anime with good animation",
        "What are the best slice of life anime?",
        "Find me a psychological thriller anime",
        "Suggest romantic comedy anime",
        "What are highly rated sci-fi anime?"
    ]
    
    for example in example_queries:
        if st.button(example, key=example):
            st.session_state['question'] = example
    
    st.markdown("---")
    st.markdown("### 🔧 How it works")
    st.markdown("""
    1. Enter your anime preferences
    2. AI searches through anime database
    3. Get personalized recommendations
    4. View detailed anime information
    """)

# Main content
st.markdown('<h1 class="main-header">🎌 Anime Discovery AI</h1>', unsafe_allow_html=True)
st.markdown('<p class="sub-header">Discover your next favorite anime with AI-powered recommendations</p>', unsafe_allow_html=True)

# Initialize session state
if 'question' not in st.session_state:
    st.session_state['question'] = ""
if 'chat_history' not in st.session_state:
    st.session_state['chat_history'] = []

# Input section
col1, col2 = st.columns([4, 1])
with col1:
    question = st.text_input(
        "What kind of anime are you looking for?",
        value=st.session_state['question'],
        placeholder="e.g., 'action anime with great story' or 'romantic comedy'",
        label_visibility="collapsed"
    )
with col2:
    ask_button = st.button("🔍 Search", use_container_width=True)

# Enhanced template for better responses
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

Keep your response concise but informative.
"""

prompt = ChatPromptTemplate.from_template(template)
chain = prompt | model

if ask_button and question.strip():
    with st.spinner("🔎 Searching through anime database..."):
        # Retrieve relevant anime
        anime_results = anime_retriever.invoke(question)
        
        # Generate AI response
        with st.spinner("🤖 Generating personalized recommendations..."):
            ai_response = chain.invoke({
                "reviews": anime_results,
                "question": question
            })
        
        # Store in chat history
        st.session_state['chat_history'].append({
            'question': question,
            'answer': ai_response,
            'results': anime_results
        })
        
        # Clear the question input
        st.session_state['question'] = ""

# Display results
if st.session_state['chat_history']:
    latest = st.session_state['chat_history'][-1]
    
    # AI Response
    st.markdown("### 🤖 AI Recommendation")
    st.markdown(f"<div style='background: #f0f2f6; color: #333; padding: 1.5rem; border-radius: 10px; margin-bottom: 2rem;'>{latest['answer']}</div>", unsafe_allow_html=True)
    
    # Anime Cards
    st.markdown("### 📺 Top Matching Anime")
    
    for i, doc in enumerate(latest['results'], 1):
        with st.expander(f"#{i} - {doc.metadata['title']}", expanded=(i == 1)):
            col1, col2, col3, col4 = st.columns(4)
            
            with col1:
                st.markdown(f"**Score:** `{doc.metadata.get('score', 'N/A')}`")
            with col2:
                st.markdown(f"**Episodes:** `{doc.metadata.get('episodes', 'N/A')}`")
            with col3:
                st.markdown(f"**Status:** `{doc.metadata.get('status', 'N/A')}`")
            with col4:
                st.markdown(f"**Year:** `{doc.metadata.get('year', 'N/A')}`")
            
            st.markdown("**Details:**")
            st.text(doc.page_content.strip())
    
    # Clear history button
    if st.button("🔄 New Search"):
        st.session_state['chat_history'] = []
        st.session_state['question'] = ""
        st.rerun()

# Show chat history
if len(st.session_state['chat_history']) > 1:
    with st.expander("📜 Previous Searches", expanded=False):
        for idx, chat in enumerate(reversed(st.session_state['chat_history'][:-1]), 1):
            st.markdown(f"**Q{idx}:** {chat['question']}")
            st.markdown(f"*{chat['answer'][:200]}...*")
            st.markdown("---")

# Footer
st.markdown("---")
st.markdown(
    "<p style='text-align: center; color: #666;'>Powered by Ollama LLM & ChromaDB | Made with ❤️ for anime fans</p>",
    unsafe_allow_html=True
)
