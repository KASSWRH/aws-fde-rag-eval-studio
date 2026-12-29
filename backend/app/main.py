from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from .data import DOCS, CASES
from .engine import Corpus, evaluate

app=FastAPI(title="RAG Eval Studio API", version="0.1.0")
app.add_middleware(CORSMiddleware, allow_origins=["http://localhost:5173"], allow_methods=["*"], allow_headers=["*"])
corpus=Corpus(DOCS)

class EvalRequest(BaseModel):
    k: int = Field(default=3, ge=1, le=10)
    cases: list[dict] | None = None

@app.get("/health")
def health(): return {"status":"ok"}

@app.get("/api/docs")
def docs(): return {"docs":DOCS}

@app.get("/api/cases")
def cases(): return {"cases":CASES}

@app.post("/api/evaluate")
def run_eval(req: EvalRequest):
    return evaluate(corpus, req.cases or CASES, k=req.k)

# AWS Lambda entry point (Mangum) - optional dependency in requirements-lambda.txt
try:
    from mangum import Mangum
    handler=Mangum(app)
except ImportError:
    handler=None
