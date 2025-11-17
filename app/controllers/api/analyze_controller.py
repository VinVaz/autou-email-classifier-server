from fastapi import APIRouter, UploadFile, File, Form, HTTPException
from fastapi.responses import JSONResponse
from app.services.mock_service import load_mock
import uuid
from datetime import datetime

router = APIRouter(prefix="/email", tags=["Email Analyzer"])

def iso_now():
    return datetime.now().replace(microsecond=0).isoformat() + "-03:00"

@router.post("/analyze")
async def analyze_email(
    text: str | None = Form(None),
    file: UploadFile | None = File(None),
    mode: str = Form("produtivo")
):
    if not text and not file:
        raise HTTPException(status_code=400, detail="Provide text or upload a file.")

    mock = load_mock(mode.lower())

    return {
        "request_id": f"req_{uuid.uuid4().hex[:8]}",
        "status": "processed",
        "received_at": iso_now(),
        "mock": True,
        "content": text[:200] if text else file.filename,
        **mock,
    }
