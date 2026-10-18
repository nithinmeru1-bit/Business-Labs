# Design

## Business problem

The business must answer customer questions faster, reduce duplicate email work, and turn vague client meetings into clear scope packages. The three systems share a central Knowledge Brain so that the product knowledge remains consistent and reusable across workflows.

## Architecture

```text
User / Staff
   | 
   +--> Task 2: Inbox Agent --> Knowledge Brain API
   |                             |
   |                             +--> knowledge base + citations + escalation
   |
   +--> Task 3: Meeting to Scope --> Knowledge Brain API
                                  |
                                  +--> feasibility checks + requirements support

Task 1: Knowledge Brain
   - sitemap crawler
   - article parser
   - image metadata preservation
   - chunking and embeddings
   - retrieval + grounded QA
   - human escalation
```

## Why the shared Knowledge Brain matters

The Knowledge Brain is the reusable layer. Email triage and proposal generation should not duplicate product logic; they should call the same API and respect the same citations and escalation rules. This reduces drift and keeps all workflows aligned with the current source-of-truth knowledge.

## Implementation choices

- Python for the Knowledge Brain and proposal engine because of data processing, retrieval, and orchestration needs.
- TypeScript for the inbox agent because the workflow is structured, typed, and suitable for Node-based tooling.
- Structured outputs and versioned prompts to improve repeatability.
- A local evaluation set for quality, reliability, cost, and latency.

## Data model

The project stores:

- articles and their metadata,
- page manifest state,
- chunk records with article and image context,
- source citations,
- email classification and outcomes,
- transcript requirements and required approvals.

## Deferred features

The scaffold intentionally keeps the following as a second-stage enhancement rather than a blocker for the assignment:

- live crawling against a full production help center
- full multimodal LLM image extraction from every screenshot
- external database deployment with production indexing
- real email delivery integration
- full web UI framework polish

## Risks and limitations

- Source articles can change without notice.
- Some questions remain unsupported despite retrieval.
- A vague transcript can still lead to assumptions unless a reviewer validates the requirements.
- Commercial commitments should always be reviewed by a human before sending.

## Next steps

1. Add a real vector store and scheduled ingestion.
2. Add live model integrations and request tracing.
3. Replace the sample email and transcript data with production-quality datasets.
4. Add a UI for review and approvals.
