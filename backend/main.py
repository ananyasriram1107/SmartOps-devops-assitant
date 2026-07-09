from fastapi import FastAPI
from pydantic import BaseModel
from backend.router import QueryRouter

app = FastAPI(title="SmartOps")
router = QueryRouter()

@app.get("/health")
def health_check():
    return {"status": "healthy"}

class QueryRequest(BaseModel):
    query: str

@app.post("/query")
def query_endpoint(request: QueryRequest):
    return router.route_query(request.query)