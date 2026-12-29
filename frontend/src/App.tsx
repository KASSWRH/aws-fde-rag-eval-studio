import { useState } from "react";
import { runEvaluation } from "./api";
import type { EvalResponse } from "./types";

export default function App() {
  const [k, setK] = useState(3);
  const [result, setResult] = useState<EvalResponse | null>(null);
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);

  async function onRun() {
    setLoading(true); setError("");
    try { setResult(await runEvaluation(k)); }
    catch (e) { setError(e instanceof Error ? e.message : "Unknown error"); }
    finally { setLoading(false); }
  }

  return (
    <main style={{ fontFamily: "system-ui", maxWidth: 900, margin: "2rem auto", padding: "0 1rem" }}>
      <h1>RAG Eval Studio</h1>
      <p>Run labelled retrieval-evaluation cases against a deterministic TF-IDF retriever.</p>
      <label>k (documents retrieved){" "}
        <input type="number" min={1} max={10} value={k} onChange={(e) => setK(Number(e.target.value))} />
      </label>{" "}
      <button onClick={onRun} disabled={loading}>{loading ? "Running…" : "Run evaluation"}</button>
      {error && <p role="alert">{error}</p>}
      {result && (
        <section>
          <h2>Summary</h2>
          <p>Passed {result.summary.passed}/{result.summary.total} · mean recall@{result.k} {result.summary.mean_recall_at_k} · mean latency {result.summary.mean_latency_ms} ms</p>
          <table>
            <thead><tr><th>Case</th><th>Retrieved</th><th>Recall</th><th>Answer contains</th><th>Result</th></tr></thead>
            <tbody>
              {result.cases.map((c) => (
                <tr key={c.id}><td>{c.question}</td><td>{c.retrieved.join(", ")}</td><td>{c.recall_at_k}</td><td>{c.answer_contains ? "yes" : "no"}</td><td>{c.passed ? "PASS" : "FAIL"}</td></tr>
              ))}
            </tbody>
          </table>
        </section>
      )}
    </main>
  );
}
