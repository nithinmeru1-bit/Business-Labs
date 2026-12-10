# Business-Labs

An AI Tech Consultant prototype for handling customer questions, drafting email responses, and turning meeting transcripts into clear project scopes.

## Services

- **Knowledge Brain** (`task1-knowledge-brain/`): returns support answers grounded in the local knowledge base.
- **Inbox Agent** (`task2-inbox-agent/`): classifies customer emails and drafts replies.
- **Meeting-to-Scope** (`task3-meeting-to-scope/`): extracts requirements and builds a feasibility-oriented scope.
- **Web app** (`main.py` and `frontend/`): provides the browser UI and inbox API.

## Run locally

Requires Python 3.11+.

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
python -m uvicorn main:app --host 0.0.0.0 --port 8000
```

Open `http://localhost:8000`. Check `http://localhost:8000/health` for the health endpoint.

## API

- `GET /health`
- `POST /knowledge` — `{"question": "How do I update my logo?"}`
- `POST /classify` — `{"email": {"subject": "...", "body": "..."}}`
- `POST /scope` — `{"transcript": "..."}`

## Vercel deployment

Connect this repository to Vercel and set the project root to the repository root. `vercel.json` configures three services: the root FastAPI app, the Knowledge Brain API, and the Meeting-to-Scope API. Rewrites send `/knowledge` and `/scope` requests to their respective services and route the remaining paths to the root app. Vercel will redeploy when changes are pushed to the configured production branch.
