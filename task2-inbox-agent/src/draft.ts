import { DraftReply, EmailCategory, KnowledgeResult } from './types.js';

export function buildDraftReply(category: EmailCategory, summary: string, knowledge: KnowledgeResult): DraftReply {
  const reply = knowledge.answer || 'Please provide a bit more detail and we will review the next steps.';
  return {
    category,
    summary,
    reply,
    evidence: knowledge.sources,
    risk: category === 'refund_cancellation' || category === 'complaint' || category === 'quote_request' ? 'high' : 'medium',
    requires_human_approval: knowledge.needs_human || category === 'refund_cancellation' || category === 'complaint',
  };
}
