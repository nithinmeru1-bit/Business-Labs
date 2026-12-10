from fastapi import Body, FastAPI, HTTPException

from .scope_builder import build_scope_from_transcript

app = FastAPI(title="Meeting-to-Scope API")


@app.get("/health")
def health() -> dict:
    return {"status": "ok", "service": "task3-meeting-to-scope"}


@app.post("/scope")
def scope(payload: dict = Body(...)) -> dict:
    transcript = payload.get("transcript") if isinstance(payload, dict) else None
    if not isinstance(transcript, str) or not transcript.strip():
        raise HTTPException(status_code=400, detail="Transcript is required.")
    return build_scope_from_transcript(transcript.strip())
