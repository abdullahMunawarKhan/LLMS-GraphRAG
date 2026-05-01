import requests
import time

def run_llm(query):
    start = time.time()

    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "llama3",   # make sure you pulled this
            "prompt": query,
            "stream": False
        }
    )

    end = time.time()

    data = response.json()

    return {
        "answer": data["response"],
        "tokens": len(data["response"].split()),  # approximate
        "latency": round(end - start, 2)
    }