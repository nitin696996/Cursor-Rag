from pydantic import BaseModel, Field


class AskRequest(BaseModel):
    question: str = Field(min_length=1, max_length=4000)


class Source(BaseModel):
    title: str
    url: str
    category: str
    score: float


class AskResponse(BaseModel):
    session_id: str
    answer: str
    sources: list[Source]
    retrieved: int


class ClearResponse(BaseModel):
    session_id: str
    ok: bool


class DocumentBrief(BaseModel):
    title: str
    category: str
    source_url: str
    filename: str
    passages: int


class StatusResponse(BaseModel):
    vectors: int
    passages: int
    briefs: int
    documents: list[DocumentBrief]


class HealthResponse(BaseModel):
    ok: bool
    vectors: int
    generation_model: str
    embedding_model: str
