# 🌐 AI Web Scraper with RAG

An AI-powered web application that scrapes website content, retrieves the most relevant information using semantic search, and generates accurate answers using Retrieval-Augmented Generation (RAG).

## Features

- Scrape content from any public website
- Semantic search using Sentence Transformers
- FAISS vector database for efficient retrieval
- Context-aware answer generation using Groq LLM
- Interactive Streamlit interface

## Tech Stack

- Python
- Streamlit
- Requests
- BeautifulSoup4
- Sentence Transformers
- FAISS
- Groq API
- NumPy

## Installation

1. Clone the repository

```bash
git clone <repository-url>
cd ragwebscrapper
```

2. Install dependencies

```bash
pip install -r requirements.txt
```

3. Create a `.env` file

```text
GROQ_API_KEY=your_api_key
```

4. Run the application

```bash
streamlit run streamlit_app.py
```

## How It Works


Website URL
     ↓
Web Scraping
     ↓
Chunking
     ↓
Embeddings
     ↓
FAISS Retrieval
     ↓
Groq LLM
     ↓
Final Answer