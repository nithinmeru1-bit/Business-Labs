export interface ReviewDecision {
  decision: 'approve' | 'edit' | 'reject' | 'needs_human';
  reason: string;
}

export function decideReviewAction(reason: string): ReviewDecision {
  return {
    decision: reason.toLowerCase().includes('unsafe') ? 'needs_human' : 'approve',
    reason,
  };
}
