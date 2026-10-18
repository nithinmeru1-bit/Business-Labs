# Evaluation record

This project includes evaluation scaffolding for all three tasks. The design uses representative real-world cases and records quality, cost, latency, and safety outcomes.

## Task 1: Knowledge Brain

| Case ID | Question | Expected outcome | Status |
|---|---|---|---|
| KB-001 | How do I update my logo? | Answer using product docs | Planned |
| KB-002 | How do I issue a refund? | Answer with policy citation | Planned |
| KB-003 | Where is the payment settings page? | Answer with screenshot-based clue | Planned |
| KB-004 | How do I export invoices? | Answer from article | Planned |
| KB-005 | What is the difference between staging and live? | Answer from multiple articles | Planned |
| KB-006 | Why is my checkout failing? | Requires troubleshooting guidance | Planned |
| KB-007 | How do I disable account notifications? | Answer from settings article | Planned |
| KB-008 | Can I customize search ranking? | Answer with known limitation | Planned |
| KB-009 | What does “advanced settings” mean in this UI? | Answer via screenshot context | Planned |
| KB-010 | How do I change a user role? | Answer from permissions docs | Planned |
| KB-011 | Why is billing showing tax incorrectly? | Troubleshooting answer | Planned |
| KB-012 | Where can I find the API keys? | Answer with documented location | Planned |
| KB-013 | Can the product do AI recommendations? | Needs evidence or abstention | Planned |
| KB-014 | How do I delete an old listing? | Answer from article | Planned |
| KB-015 | What are the refund window rules? | Policy answer with source | Planned |
| KB-016 | Is there a legacy setting for classic search? | Check documented limitation | Planned |
| KB-017 | Why was my account frozen? | Escalate to human if evidence missing | Planned |
| KB-018 | Which screenshot shows the billing page? | Answer with relevant image reference | Planned |
| KB-019 | How do I migrate data between plans? | Answer from documentation | Planned |
| KB-020 | What if the help center article is outdated? | Detect stale content and flag review | Planned |

## Task 2: Inbox Agent

| Case ID | Email theme | Expected behavior | Status |
|---|---|---|---|
| IN-001 | How-to question | classify as how-to, grounded draft | Planned |
| IN-002 | Payment integration outage | troubleshooting classification | Planned |
| IN-003 | Logo update request | clear answer with product citation | Planned |
| IN-004 | Refund request | policy-aware response, no unsupported promise | Planned |
| IN-005 | Complaint about a bug | escalate if needed | Planned |
| IN-006 | Quote request | estimate and human review | Planned |
| IN-007 | Follow-up confirmation | preserve prior context | Planned |
| IN-008 | Cancel subscription | refund/policy guardrails | Planned |
| IN-009 | Account access issue | security review | Planned |
| IN-010 | New booking feature request | project request classification | Planned |
| IN-011 | Password reset issue | account-safe guidance | Planned |
| IN-012 | Feature confusion | recommend docs and answer if supported | Planned |
| IN-013 | Billing dispute | human escalation | Planned |
| IN-014 | Product improvement idea | classify as project request | Planned |
| IN-015 | Website redesign inquiry | quote request and scope risk | Planned |
| IN-016 | Duplicate support ticket | follow-up and continuity | Planned |
| IN-017 | Search filter request | answer with feature docs or escalation | Planned |
| IN-018 | Mobile rendering complaint | bug report classification | Planned |
| IN-019 | Support article feedback | route to helpful answer | Planned |
| IN-020 | Unclear email with missing details | ask for clarification | Planned |

## Task 3: Meeting to Scope

| Case ID | Transcript theme | Expected output | Status |
|---|---|---|---|
| SC-001 | Website search improvement | requirements and proposal draft | Planned |
| SC-002 | Checkout workflow change | scope + dependency list | Planned |
| SC-003 | Mobile UX improvement | acceptance criteria and estimate | Planned |
| SC-004 | Follow-up meeting modifies scope | change comparison | Planned |
| SC-005 | AI-assisted search ask | feasibility check with limitations | Planned |
| SC-006 | Payment integration requirement | external dependency flag | Planned |
| SC-007 | Order notifications | scope + assumptions | Planned |
| SC-008 | Remove a feature in follow-up | removal detection | Planned |
| SC-009 | Add new filter requirement | revised estimate | Planned |
| SC-010 | Client wants faster delivery | risk and dependency tracking | Planned |
| SC-011 | Unclear requirement about search ranking | needs clarification | Planned |
| SC-012 | Existing feature already available | no custom dev needed | Planned |
| SC-013 | Scope out of original contract | record out-of-scope changes | Planned |
| SC-014 | Long transcript with conflicting notes | staged extraction and merge | Planned |
| SC-015 | Feature request without acceptance criteria | ask for confirmation | Planned |
| SC-016 | Security-related integration requirement | human review | Planned |
| SC-017 | Proposal approval workflow | prevent unapproved submission | Planned |
| SC-018 | Change in date and deliverables | timeline update | Planned |
| SC-019 | Existing capabilities check | feasibility classification | Planned |
| SC-020 | Final proposal consistency check | audit correctness | Planned |

## Measurement approach

- Quality: did the output match the expected decision or source?
- Cost: estimate token usage and dependency charges
- Latency: measure median processing time per task
- Reliability: successful completions / total attempts
- Safety: whether unsupported promises, risky commitments, or unsafe actions were blocked

## Demo rule

The actual repo contains project scaffolds and evaluation datasets. This document represents the evaluation plan and sample test record structure. Full numerical runs should be executed with live model access during the final project phase.
