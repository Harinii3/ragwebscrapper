from sentence_transformers import SentenceTransformer
import numpy as np

def create_embeddings(text):

    chunk_size = 500

    chunks = []

    for i in range(0, len(text), chunk_size):
        chunks.append(text[i:i + chunk_size])

    print("\nTotal Chunks:", len(chunks))
    print("\nFirst Chunk:\n")
    print(chunks[0])

    print("\nLoading embedding model...")

    model = SentenceTransformer("all-MiniLM-L6-v2")

    embeddings = model.encode(chunks)

    embeddings = np.array(embeddings).astype("float32")

    print("Embedding Shape:", embeddings.shape)

    return chunks, embeddings, model