export type EmailCategory =
  | 'how_to'
  | 'troubleshooting'
  | 'project_request'
  | 'refund_cancellation'
  | 'complaint'
  | 'quote_request'
  | 'follow_up';

export interface EmailMessage {
  from: string;
  subject: string;
  body: string;
}

export interface SourceReference {
  title: string;
  url: string;
  relevance: number;
}

export interface KnowledgeResult {
  answer: string;
  status: 'answered' | 'needs_human';
  confidence: number;
  sources: SourceReference[];
  needs_human: boolean;
}

export interface DraftReply {
  category: EmailCategory;
  summary: string;
  reply: string;
  evidence: SourceReference[];
  risk: 'low' | 'medium' | 'high';
  requires_human_approval: boolean;
}
