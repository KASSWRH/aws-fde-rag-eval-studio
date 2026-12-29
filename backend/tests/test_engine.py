import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from app.data import DOCS, CASES
from app.engine import Corpus, evaluate

def test_retrieval_finds_lambda():
    hits=Corpus(DOCS).search("Lambda scales automatically", k=2)
    assert hits and hits[0]["id"]=="doc-aws-lambda"

def test_eval_summary():
    result=evaluate(Corpus(DOCS), CASES, k=3)
    assert result["summary"]["total"]==len(CASES)
    assert 0 <= result["summary"]["mean_recall_at_k"] <= 1
    assert all("latency_ms" in c for c in result["cases"])

def test_no_match():
    assert Corpus(DOCS).search("zzzzqqqq", k=3)==[]
