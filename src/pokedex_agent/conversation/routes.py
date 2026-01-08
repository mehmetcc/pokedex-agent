from dataclasses import dataclass
from datetime import datetime

from pokedex_agent.conversation.conversation import get_conversation_manager

from fastapi import APIRouter, HTTPException

conversation_router = APIRouter()


@dataclass
class ConversationListResponse:
    conversations: list[str]
    count: int


@conversation_router.post("/new")
async def new_conversation() -> dict:
    """Create a new conversation and return its ID."""
    manager = get_conversation_manager()
    conversation = manager.get_or_create()
    return {
        "conversation_id": conversation.conversation_id,
        "created_at": datetime.now().timestamp(),
    }


@conversation_router.delete("/{conversation_id}")
async def delete_conversation(conversation_id: str) -> dict:
    """Delete a conversation and its history."""
    manager = get_conversation_manager()
    deleted = manager.delete(conversation_id)

    if not deleted:
        raise HTTPException(status_code=404, detail="Conversation not found")

    return {"deleted": conversation_id}


@conversation_router.get("")
async def list_conversations() -> ConversationListResponse:
    """List all active conversations."""
    manager = get_conversation_manager()
    conversations = manager.list_conversations()
    return ConversationListResponse(
        conversations=conversations,
        count=len(conversations),
    )
