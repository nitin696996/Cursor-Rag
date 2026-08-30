from collections import defaultdict
from contextlib import asynccontextmanager
from pathlib import Path
from typing import Annotated
from uuid import uuid4

from fastapi import APIRouter, FastAPI, Header, HTTPException
from fastapi.concurrency import run_in_threadpool
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from app.engine import (
    EMBEDDING_MODEL,
    GENERATION_MODEL,
    MAX_HISTORY_MESSAGES,
    get_engine,
)
from app.schemas import (
    AskRequest,
    AskResponse,
    ClearResponse,
    HealthResponse,
    StatusResponse,
)

STATIC_DIR = Path(__file__).resolve().parent / "static"
sessions: dict[str, list] = defaultdict(list)
SessionHeader = Annotated[str | None, Header()]


@asynccontextmanager
async def lifespan(_app: FastAPI):
    get_engine()
    yield


app = FastAPI(
    title="Cursor Facts",
    description="HTTP adapter around the existing FAISS + Gemini RAG pipeline.",
    lifespan=lifespan,
)
api = APIRouter(prefix="/api", tags=["rag"])


def _trim(history: list) -> None:
    if len(history) > MAX_HISTORY_MESSAGES:
        del history[:-MAX_HISTORY_MESSAGES]


def _session_id(raw: str | None) -> str:
    if raw and raw.strip():
        return raw.strip()
    return str(uuid4())


@api.get("/health", response_model=HealthResponse)
def health() -> HealthResponse:
    engine = get_engine()
    return HealthResponse(
        ok=True,
        vectors=int(engine.index.ntotal),
        generation_model=GENERATION_MODEL,
        embedding_model=EMBEDDING_MODEL,
    )


@api.get("/status", response_model=StatusResponse)
def status() -> StatusResponse:
    return StatusResponse.model_validate(get_engine().status())


@api.post("/ask", response_model=AskResponse)
async def ask(
    body: AskRequest,
    x_session_id: SessionHeader = None,
) -> AskResponse:
    sid = _session_id(x_session_id)
    history = sessions[sid]
    question = body.question.strip()
    if not question:
        raise HTTPException(status_code=400, detail="Question is empty.")

    history.append({"role": "user", "message": question})
    _trim(history)

    try:
        result = await run_in_threadpool(
            get_engine().ask,
            question,
            history[:-1],
        )
    except Exception as e:
        history.pop()
        raise HTTPException(
            status_code=500,
            detail=f"{type(e).__name__}: {e}",
        ) from e

    history.append({"role": "assistant", "message": result["answer"]})
    _trim(history)
    return AskResponse(session_id=sid, **result)


@api.post("/clear", response_model=ClearResponse)
def clear(x_session_id: SessionHeader = None) -> ClearResponse:
    sid = _session_id(x_session_id)
    sessions[sid] = []
    return ClearResponse(session_id=sid, ok=True)


app.include_router(api)


@app.get("/")
def index():
    return FileResponse(STATIC_DIR / "index.html")


app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")
