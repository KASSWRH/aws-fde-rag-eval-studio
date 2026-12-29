"""Deterministic retrieval + eval metrics. No external model calls."""
import math, re, time
from collections import Counter

TOKEN=re.compile(r"[a-z0-9]+")
def tokens(text): return TOKEN.findall(text.lower())

class Corpus:
    def __init__(self, docs):
        self.docs=docs
        self.tf=[Counter(tokens(d["title"]+" "+d["text"])) for d in docs]
        df=Counter()
        for c in self.tf: df.update(c.keys())
        n=len(docs) or 1
        self.idf={t: math.log((n+1)/(v+1))+1 for t,v in df.items()}
    def search(self, query, k=3):
        q=Counter(tokens(query)); scored=[]
        for doc,c in zip(self.docs,self.tf):
            score=sum(q[t]*(1+math.log(c[t]))*self.idf.get(t,1) for t in q if t in c)
            if score>0: scored.append((score,doc))
        scored.sort(key=lambda x:(-x[0],x[1]["id"]))
        return [{"id":d["id"],"title":d["title"],"text":d["text"],"score":round(s,4)} for s,d in scored[:k]]

def answer_from(hits):
    if not hits: return "No relevant document found."
    return hits[0]["text"]

def evaluate(corpus, cases, k=3):
    rows=[]; start=time.perf_counter()
    for case in cases:
        t0=time.perf_counter(); hits=corpus.search(case["question"],k=k)
        ans=answer_from(hits); retrieved=[h["id"] for h in hits]
        expected=set(case.get("expected_doc_ids",[]))
        recall=(len(expected & set(retrieved))/len(expected)) if expected else 0.0
        contains=all(s.lower() in ans.lower() for s in case.get("expected_contains",[]))
        rows.append({"id":case["id"],"question":case["question"],"retrieved":retrieved,
          "expected_doc_ids":sorted(expected),"recall_at_k":round(recall,4),
          "answer":ans,"answer_contains":contains,
          "passed": bool(recall==1.0 and contains),
          "latency_ms":round((time.perf_counter()-t0)*1000,3)})
    n=len(rows) or 1
    return {"k":k,"cases":rows,"summary":{
      "total":len(rows),"passed":sum(r["passed"] for r in rows),
      "pass_rate":round(sum(r["passed"] for r in rows)/n,4),
      "mean_recall_at_k":round(sum(r["recall_at_k"] for r in rows)/n,4),
      "mean_latency_ms":round(sum(r["latency_ms"] for r in rows)/n,3),
      "total_latency_ms":round((time.perf_counter()-start)*1000,3)}}
