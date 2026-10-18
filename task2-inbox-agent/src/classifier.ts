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

export function classifyEmail(email: EmailMessage): EmailCategory {
  const combined = `${email.subject} ${email.body}`.toLowerCase();

  if (combined.includes('logo') || combined.includes('how do i') || combined.includes('update')) return 'how_to';
  if (combined.includes('refund') || combined.includes('cancel')) return 'refund_cancellation';
  if (combined.includes('bug') || combined.includes('error') || combined.includes('issue')) return 'troubleshooting';
  if (combined.includes('quote') || combined.includes('pricing') || combined.includes('estimate')) return 'quote_request';
  if (combined.includes('project') || combined.includes('feature') || combined.includes('custom')) return 'project_request';
  if (combined.includes('complaint') || combined.includes('broken') || combined.includes('poor')) return 'complaint';
  return 'follow_up';
}
