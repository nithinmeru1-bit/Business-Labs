export interface KnowledgeResult {
  answer: string;
  status: 'answered' | 'needs_human';
  confidence: number;
  sources: Array<{ title: string; url: string; relevance: number }>;
  needs_human: boolean;
}

export async function queryKnowledge(question: string): Promise<KnowledgeResult> {
  const response = await fetch('http://localhost:8000/query', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ question, context: 'inbox-agent' }),
  });

  if (!response.ok) {
    throw new Error(`Knowledge API error: ${response.status}`);
  }

  return response.json() as Promise<KnowledgeResult>;
}
