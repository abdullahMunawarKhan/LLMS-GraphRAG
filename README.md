
# GraphRAG Hackathon Project

## Project Status
This project is a work in progress for a GraphRAG hackathon. It currently implements basic LLM and RAG (Retrieval-Augmented Generation) endpoints using FastAPI.

## Project Structure
```
LLM/
├── backend/
│   ├── main.py              # FastAPI application entry point
│   ├── llm_pipeline.py      # LLM pipeline implementation
│   ├── rag_pipeline.py      # RAG pipeline implementation
│   └── graphrag_pipeline.py # GraphRAG pipeline (in progress)
├── data/
│   └── legal_data.txt       # Sample legal data
├── .venv/                    # Virtual environment
├── venv/                     # Another virtual environment
├── requirements.txt          # Python dependencies
├── .env                      # Environment variables
└── .gitignore                # Git ignore rules
```

## API Endpoints
- `GET /` - Welcome message
- `GET /llm?query=...` - Query the LLM directly
- `GET /rag?query=...` - Query using RAG

## Setup Instructions
1. Create and activate a virtual environment
2. Install dependencies: `pip install -r requirements.txt`
3. Set up environment variables in `.env`
4. Run the server: `uvicorn backend.main:app --reload`

## Technologies Used
- FastAPI - Web framework
- LangChain - LLM orchestration
- FAISS - Vector database
- OpenAI - LLM provider

## Next Steps
- Complete GraphRAG pipeline implementation
- Add more data sources
- Implement frontend interface
- Add unit tests
