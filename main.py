from fastapi import FastAPI
from pydantic import BaseModel
from rag import query_rag_bot

app = FastAPI(title="RAG Chatbot API")

# Request schema
class Query(BaseModel):
    question: str

# API endpoint
@app.post("/query")
def ask_question(query: Query):
    answer = query_rag_bot(query.question)
    return {"answer": answer}

# Optional root endpoint
@app.get("/")
def root():
    return {"message": "RAG Bot API is running"}
