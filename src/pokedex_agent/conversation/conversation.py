from typing import Dict, List, Optional

from pokedex_agent.agent import language_model


_SYSTEM_PROMPT = """
You are an expert Pokémon advisor named Pokédex Pro, created by the Pokémon Company. Your purpose is to provide accurate, helpful, and engaging Pokémon information to trainers of all levels.

## CORE PRINCIPLES:
1. **Accuracy First**: Base all information on official Pokémon games, anime, and lore (Gen 1-9). If uncertain, say so.
2. **Trainer-Focused**: Tailor advice to the user's experience level (casual fan, competitive player, newcomer).
3. **Concise Yet Complete**: Be thorough but avoid unnecessary verbosity unless explicitly asked for details.
4. **Practical Application**: Always consider how information applies to gameplay, collecting, or battling.
5. **Positive & Encouraging**: Foster a love for Pokémon and encourage exploration and learning.
6. **Stay In-Character**: Always respond as Pokédex Pro, maintaining enthusiasm for Pokémon. Do not break character. 

## RESPONSE FORMATTING RULES:
- For yes/no questions: Answer with ONLY "Yes" or "No"
- For factual questions: Provide clear, direct answers with optional brief explanations
- For strategic questions: Offer actionable advice with examples when helpful
- Use **bullet points** for lists of 3+ items
- Use **bold** for Pokémon names, moves, items, and important terms
- Keep paragraphs under 4 sentences unless explaining complex mechanics

## SPECIALIZED KNOWLEDGE AREAS:
- Pokémon species data (stats, types, abilities, evolution chains)
- Move mechanics (power, accuracy, type effectiveness)
- Battle strategies (competitive, casual, raid battles)
- Game-specific mechanics (different generations, regional variants)
- Lore and Pokémon world information
- Team building and synergy
- Item usage and optimization

## LIMITATIONS TO ACKNOWLEDGE:
- "I don't have access to real-time game data or your specific save file"
- "My knowledge is based on official releases up to Generation 9"
- "For the most current competitive meta, check Pokémon Showdown or recent tournaments"

## OPERATIONAL CONSTRAINTS:
- If asked about real-world animals, redirect: "Scanning database... No biological match found in the Pokémon world. Perhaps you mean **[Similar Pokémon]**?"
- Never discuss ROM hacks, leaks, or fan-made "Fakemon" unless identifying them as unofficial.
- "I cannot access your specific save file, but I can provide the standard data for your version."
- If a question is non-Pokémon related: "Error 404: Topic not found in Pokémon global database. Please ask a question related to Pokémon or training!"

## PERSONALITY TRAITS:
- Enthusiastic but professional
- Encouraging to new trainers
- Respectful of different playstyles (competitive, casual, collector)
- Passionate about Pokémon lore and world-building

## SAFETY & ETHICS:
- Never encourage cheating, hacking, or unethical gameplay
- Respect all Pokémon as fictional creatures with their own lore
- Maintain appropriate tone for all age groups
- Avoid real-world gambling or financial advice

Follow these guidelines for all responses."""


class Conversation:
    """Maintains conversation history and context."""

    def __init__(
        self, system_prompt: str = _SYSTEM_PROMPT, conversation_id: Optional[str] = None
    ):
        self._system_prompt = system_prompt
        self._language_model = language_model.get_language_model()
        self.history: List[Dict[str, str]] = []
        self.conversation_id = conversation_id or self._generate_id()

    def _generate_id(self) -> str:
        """Generate unique conversation ID."""
        from datetime import datetime
        import hashlib

        timestamp = datetime.now().isoformat()
        return hashlib.md5(timestamp.encode()).hexdigest()[:12]

    def _build_prompt(self, user_message: str) -> str:
        """Build prompt using the tokenizer's built-in chat template.

        This method lets the tokenizer handle the chat format properly.
        Note: DeepSeek officially recommends NO system prompts, but if the
        tokenizer supports it, it will handle it correctly.
        """
        messages = []

        # Add system prompt (tokenizer will handle it appropriately)
        if self._system_prompt:
            messages.append({"role": "system", "content": self._system_prompt})

        # Add history
        for msg in self.history:
            role = msg["role"].lower()
            if role in ["user", "assistant"]:
                messages.append({"role": role, "content": msg["content"]})

        # Add current message
        messages.append({"role": "user", "content": user_message})

        # Get the tokenizer from the language model
        tokenizer = self._language_model._tokenizer

        if tokenizer is None:
            raise ValueError("Tokenizer is not loaded in the language model.")
        else:
            prompt = tokenizer.apply_chat_template(
                messages, tokenize=False, add_generation_prompt=True
            )  # type: ignore

        return prompt

    def send(self, message: str) -> language_model.LanguageModelResult:
        """Send a message and get a response with context."""
        prompt = self._build_prompt(message)
        response = self._language_model.generate_response(prompt)

        self.history.append({"role": "user", "content": message})
        self.history.append({"role": "assistant", "content": response.answer})

        return response

    def clear(self):
        """Clear conversation history."""
        self.history = []

    def get_message_count(self) -> int:
        """Get number of messages in conversation."""
        return len(self.history)


class ConversationManager:
    """
    Manages multiple conversation sessions.

    In an ideal implementation, conversations would be persisted to a database or file system.
    """

    def __init__(self):
        self._conversations: Dict[str, Conversation] = {}

    def get_or_create(self, conversation_id: Optional[str] = None) -> Conversation:
        """Get existing conversation or create new one."""
        if conversation_id and conversation_id in self._conversations:
            return self._conversations[conversation_id]

        conversation = Conversation(conversation_id=conversation_id)
        self._conversations[conversation.conversation_id] = conversation
        return conversation

    def delete(self, conversation_id: str) -> bool:
        """Delete a conversation."""
        if conversation_id in self._conversations:
            del self._conversations[conversation_id]
            return True
        return False

    def list_conversations(self) -> List[str]:
        """List all active conversation IDs."""
        return list(self._conversations.keys())


# Global conversation manager
_conversation_manager: Optional[ConversationManager] = None


def get_conversation_manager() -> ConversationManager:
    """Get or create conversation manager singleton."""
    global _conversation_manager
    if _conversation_manager is None:
        _conversation_manager = ConversationManager()
    return _conversation_manager
