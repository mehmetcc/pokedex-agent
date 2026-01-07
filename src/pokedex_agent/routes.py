from dataclasses import dataclass
from fastapi import APIRouter
from datetime import datetime


@dataclass
class PromptRequest:
    query: str


@dataclass
class PromptResponse:
    query: str
    answer: str
    created_at: float


router = APIRouter()


@router.post("/prompt", tags=["Prompt"])
async def post_prompt(request: PromptRequest) -> PromptResponse:
    # For now, we are just going to echo back the query as the response
    return PromptResponse(
        query=request.query, answer=request.query, created_at=datetime.now().timestamp()
    )
