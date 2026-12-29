export interface EvalCaseResult {
  id: string; question: string; retrieved: string[]; expected_doc_ids: string[];
  recall_at_k: number; answer: string; answer_contains: boolean; passed: boolean; latency_ms: number;
}
export interface EvalResponse {
  k: number; cases: EvalCaseResult[];
  summary: { total: number; passed: number; pass_rate: number; mean_recall_at_k: number; mean_latency_ms: number; total_latency_ms: number };
}
