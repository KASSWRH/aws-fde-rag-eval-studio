import type { EvalResponse } from "./types";
export async function runEvaluation(k: number): Promise<EvalResponse> {
  const res = await fetch("/api/evaluate", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ k }) });
  if (!res.ok) throw new Error(`Evaluation failed: ${res.status}`);
  return res.json() as Promise<EvalResponse>;
}
