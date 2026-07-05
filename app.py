
from groq import Groq
import faiss
import numpy as np
from scraper import scrape_website
from embeddings import create_embeddings
from retrieval import retrieve_chunks
from llm import generate_answer
from dotenv import load_dotenv
import os

load_dotenv()

groq_api_key = os.getenv("GROQ_API_KEY")
client = Groq(api_key=groq_api_key)

url = input("Enter website URL: ")

all_text = scrape_website(url)

print(all_text[:1000])
chunks, embeddings, model = create_embeddings(all_text)

query = input("\nAsk a question: ")

context = retrieve_chunks(
    embeddings,
    model,
    chunks,
    query
)
answer = generate_answer(context, query)

print("\n========== FINAL ANSWER ==========\n")
print(answer)
