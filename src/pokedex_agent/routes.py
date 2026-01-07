from dataclasses import dataclass
from fastapi import APIRouter
from datetime import datetime

from pokedex_agent import language_model


@dataclass
class PromptRequest:
    query: str


@dataclass
class PromptResponse:
    query: str
    answer: str
    thoughts: list[str]
    created_at: float


router = APIRouter()


@router.post("/prompt", tags=["Prompt"])
async def post_prompt(request: PromptRequest) -> PromptResponse:
    """Handle a prompt request and return the language model's response."""

    lm_result = language_model.generate_response(request.query)

    return PromptResponse(
        query=request.query,
        answer=lm_result.answer,
        thoughts=lm_result.thoughts,
        created_at=datetime.now().timestamp(),
    )
