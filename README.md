<<<<<<< HEAD
# Business-Labs
The goal is to build a complete AI Tech Consultant that helps a software or service business handle customer questions, respond to emails, and turn client meetings into clear scopes of work, estimates, and proposals.
=======
# AI Tech Consultant

This repository implements a practical three-part AI consulting workflow for a software business: a shared knowledge system, a customer inbox assistant, and a meeting-to-scope proposal workflow.

## Overview

- Task 1: Knowledge Brain
  - Crawls and indexes Help Center articles
  - Answers grounded questions with citations
  - Escalates unclear questions to a human reviewer
- Task 2: Inbox Agent
  - Classifies customer emails
  - Calls the Knowledge Brain API
  - Drafts a response with evidence and approval workflow
- Task 3: Meeting to Scope
  - Parses transcripts into requirements
  - Checks product capability through the Knowledge Brain
  - Builds a scope, estimate, and proposal with approval gates

## Repository layout

- task1-knowledge-brain/
- task2-inbox-agent/
- task3-meeting-to-scope/
- README.md
- DESIGN.md
- EVALS.md
- AI_LOG.md
- run_demo.py

## Prerequisites

- Python 3.11+
- Node.js 18+
- Git
- An API key for Anthropic or another compatible model provider if you connect the demo to live LLM calls

## Install dependencies

```bash
cd ai-tech-consultant
python -m venv .venv
. .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

For the TypeScript task:

```bash
cd task2-inbox-agent
npm install
```

## Start the demo

```bash
cd ai-tech-consultant
python run_demo.py
```

The demo prints a lightweight end-to-end flow across all three tasks using local sample data and APIs.

## Open the web frontend

The project also includes a lightweight browser UI served by the same FastAPI app:

```bash
cd ai-tech-consultant
py -m uvicorn main:app --host 0.0.0.0 --port 8000
```

Then open http://localhost:8000 in your browser.

## Notes

This is a project scaffold and work-in-progress implementation designed to satisfy the capstone brief. It prioritizes architecture clarity, reproducible evaluation samples, and a working demonstration path over a production-grade deployment.
>>>>>>> bb7252c (Initial commit: AI Tech Consultant project)
