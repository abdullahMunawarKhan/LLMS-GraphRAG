from sentence_transformers import SentenceTransformer
import faiss
import numpy as np
import requests
import time

# -----------------------------
# LOAD EMBEDDING MODEL
# -----------------------------
model = SentenceTransformer('all-MiniLM-L6-v2')

# -----------------------------
# LOAD DATA
# -----------------------------
with open("data/legal_data.txt", "r", encoding="utf-8") as f:
    documents = [line.strip() for line in f.readlines() if line.strip()]

# -----------------------------
# CREATE EMBEDDINGS
# -----------------------------
doc_embeddings = model.encode(documents)

# -----------------------------
# CREATE FAISS INDEX
# -----------------------------
dimension = doc_embeddings.shape[1]
index = faiss.IndexFlatL2(dimension)
index.add(np.array(doc_embeddings))


# -----------------------------
# RAG FUNCTION
# -----------------------------
def run_rag(query):
    start = time.time()

    try:
        # Encode query
        query_embedding = model.encode([query])

        # Retrieve top-k documents
        k = 2
        distances, indices = index.search(np.array(query_embedding), k)

        # Build context
        context = " ".join([documents[i] for i in indices[0]])

        # -----------------------------
        # IMPROVED PROMPT
        # -----------------------------
        prompt = f"""
You are a legal assistant.

Use ONLY the context below to answer the question.
If the answer is not in the context, say "I don't know based on the provided data."

Context:
{context}

Question:
{query}

Answer:
"""

        # -----------------------------
        # CALL OLLAMA
        # -----------------------------
        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": "llama3",
                "prompt": prompt,
                "stream": False
            }
        )

        end = time.time()

        data = response.json()
        print("OLLAMA RESPONSE:", data)  # Debug

        # Safe extraction
        answer = data.get("response", "Error: No response from model")

        return {
            "answer": answer.strip(),
            "tokens": len(answer.split()),  # approximate
            "latency": round(end - start, 2)
        }

    except Exception as e:
        return {
            "answer": f"Error occurred: {str(e)}",
            "tokens": 0,
            "latency": 0
        }

