import streamlit as st

from scraper import scrape_website
from embeddings import create_embeddings
from retrieval import retrieve_chunks
from llm import generate_answer

st.set_page_config(
    page_title="AI Web Scraper with RAG",
    page_icon="🌐",
    layout="wide"
)

st.title("🌐 AI Web Scraper with RAG")

st.write("Analyze any webpage using Retrieval-Augmented Generation (RAG).")

url = st.text_input(
    "Website URL",
    placeholder="https://example.com"
)

question = st.text_input(
    "Ask your question",
    placeholder="Enter your question here..."
)

if st.button("🚀 Get Answer"):

    if not url or not question:
        st.warning("Please enter both the website URL and your question.")
    else:

        with st.spinner("Scraping Website..."):
            all_text = scrape_website(url)

        with st.spinner("Creating Embeddings..."):
            chunks, embeddings, model = create_embeddings(all_text)

        with st.spinner("Searching Relevant Chunks..."):
            context = retrieve_chunks(
                embeddings,
                model,
                chunks,
                question
            )

        with st.spinner("Generating Answer..."):
            answer = generate_answer(context, question)

        st.success("Answer Generated Successfully!")

        st.subheader("Answer")

        st.write(answer)