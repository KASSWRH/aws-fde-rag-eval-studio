# RAG Eval Studio

A small full-stack personal project built on **2026-12-29** to practise the
skills a Forward Deployed Engineer role combines: a React + TypeScript
frontend, a Python FastAPI backend, retrieval-augmented generation (RAG)
evaluation, and AWS deployment design.

> **AI assistance disclosure:** this project was built with AI assistance
> (Muse Spark) on 2026-12-29, at Kasswrh Al-mohamadi's direction, as a
> learning / portfolio exercise. It has **not** been deployed to AWS and no
> production metrics are claimed. All data is synthetic sample data.

## What it does

- **Backend (FastAPI):** deterministic TF-IDF retrieval over a 6-document
  sample corpus, extractive answer from the top hit, and an evaluation
  endpoint that runs labelled cases and reports:
  - `recall@k` — fraction of expected documents retrieved in the top k
  - `answer_contains` — whether the answer contains every expected phrase
  - per-case and mean `latency_ms`
  - pass/fail per case (recall = 1.0 and answer contains) and pass rate
- **Frontend (React + TypeScript + Vite):** choose k, run the evaluation,
  see the summary and a per-case results table. Types are shared via
  `frontend/src/types.ts`; API calls live in `frontend/src/api.ts`.
- **AWS design (`infra/template.yaml`):** SAM template for a Lambda
  function (FastAPI via Mangum) behind an HTTP API (API Gateway), plus an
  S3 bucket for the static React build. Template only — not deployed.
- **Dockerfile:** multi-stage build (Node builds the frontend, Python
  serves the API).

## Architecture

```
React + TS (Vite)  --POST /api/evaluate-->  FastAPI
  k selector, results table                  TF-IDF retriever -> extractive answer
                                             eval metrics: recall@k, contains, latency
AWS (designed, not deployed):
  S3 static website (React build)   API Gateway HTTP API -> Lambda (Mangum + FastAPI)
```

## Run locally

Backend:

```bash
cd backend
python3 -m venv .venv && . .venv/bin/activate
pip install -r requirements-dev.txt
uvicorn app.main:app --reload --port 8000
pytest -q
```

Frontend (second terminal):

```bash
cd frontend
npm install
npm run dev        # http://localhost:5173, proxies /api to :8000
npm run typecheck
npm run build
```

Docker:

```bash
docker build -t rag-eval-studio .
docker run -p 8000:8000 rag-eval-studio
```

AWS template validation (optional, requires AWS SAM CLI):

```bash
sam validate --template infra/template.yaml
# Deploying is intentionally out of scope for this exercise.
```

## Gaps this covers / honest limits

- Covers: React + TypeScript components/state/typed API client, Vite build,
  FastAPI endpoints with Pydantic validation, RAG retrieval, eval-framework
  basics (labelled cases, recall@k, contains checks, latency), pytest +
  TestClient tests, Docker, SAM/Lambda/API Gateway/S3 design.
- Limits: retrieval is TF-IDF, not embeddings; the "answer" is extractive,
  no LLM is called; sample corpus is tiny and synthetic; AWS template is
  validated for syntax only and was never deployed. Results on the sample
  cases therefore say nothing about production quality.
