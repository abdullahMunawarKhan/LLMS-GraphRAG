from fastapi import FastAPI
from backend.llm_pipeline import run_llm
from backend.rag_pipeline import run_rag

app = FastAPI()

@app.get("/")
def home():
    return {"message": "GraphRAG Hackathon API Running"}

@app.get("/llm")
def llm_endpoint(query: str):
    return run_llm(query)

@app.get("/rag")
def rag_endpoint(query: str):
    return run_rag(query)