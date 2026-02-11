import faiss
import numpy as np
from sentence_transformers import SentenceTransformer
from data_loader import load_evidence

# Load local embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Load documents
documents = load_evidence()

# Build FAISS index
def build_index():
    texts = [doc["content"] for doc in documents]

    embeddings = model.encode(texts)

    embedding_matrix = np.array(embeddings).astype("float32")

    dimension = embedding_matrix.shape[1]
    index = faiss.IndexFlatL2(dimension)
    index.add(embedding_matrix)

    return index, documents


# Similarity search
def search(query, k=2):
    index, docs = build_index()

    query_embedding = model.encode([query])
    query_embedding = np.array(query_embedding).astype("float32")

    distances, indices = index.search(query_embedding, k)

    results = []
    for i in indices[0]:
        results.append(docs[i])

    return results


if __name__ == "__main__":
    results = search("What color was the car?")
    print(results)
