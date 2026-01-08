from dataclasses import dataclass
from typing import Optional
from datetime import datetime
from fastapi import APIRouter
from pokedex_agent.conversation.conversation import get_conversation_manager

from pokedex_agent.agent.language_model import get_language_model


@dataclass
class PromptRequest:
    query: str
    conversation_id: Optional[str] = None


@dataclass
class PromptResponse:
    query: str
    answer: str
    thoughts: list[str]
    created_at: float
    conversation_id: Optional[str] = None
    message_count: Optional[int] = None


agent_router = APIRouter()


@agent_router.post("/prompt")
async def prompt(request: PromptRequest) -> PromptResponse:
    """
    Generate a response.
    - Without conversation_id: Stateless single response
    - With conversation_id: Maintains conversation context
    """
    if request.conversation_id:
        manager = get_conversation_manager()
        conversation = manager.get_or_create(request.conversation_id)
        lm_response = conversation.send(request.query)

        return PromptResponse(
            query=request.query,
            answer=lm_response.answer,
            thoughts=lm_response.thoughts,
            created_at=datetime.now().timestamp(),
            conversation_id=conversation.conversation_id,
            message_count=conversation.get_message_count(),
        )
    else:
        lm_response = get_language_model().generate_response(request.query)
        return PromptResponse(
            query=request.query,
            answer=lm_response.answer,
            thoughts=lm_response.thoughts,
            created_at=datetime.now().timestamp(),
        )
