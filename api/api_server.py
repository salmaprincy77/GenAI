from fastapi import FastAPI
from pydantic import BaseModel
from embeddings.embedding_model import get_embedding
from vector_db.vector_store import VectorStore
from utils.preprocess import load_logs, extract_text

app = FastAPI()

# Load logs and build vector DB
logs = load_logs('data/logs.json')
dim = 384  # embedding size for MiniLM
vector_store = VectorStore(dim)

for log in logs:
    text = extract_text(log)
    embedding = get_embedding(text)
    vector_store.add_log(embedding, log)

class Query(BaseModel):
    query: str

@app.post("/search")
def search_logs(query: Query):
    query_emb = get_embedding(query.query)
    results = vector_store.search(query_emb)
    return results