import faiss

def retrieve_chunks(embeddings, model, chunks, query):

    dimension = embeddings.shape[1]

    index = faiss.IndexFlatL2(dimension)

    index.add(embeddings)

    print("\nTotal vectors stored:", index.ntotal)

    query_embedding = model.encode([query]).astype("float32")

    distances, indices = index.search(query_embedding, k=3)

    print("\nMost Relevant Chunks:\n")

    context = ""

    for rank, i in enumerate(indices[0], start=1):
        print(f"\n===== Result {rank} (Chunk {i}) =====")
        print(chunks[i])

        context += chunks[i] + "\n\n"

    return context