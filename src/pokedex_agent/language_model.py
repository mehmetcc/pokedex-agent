from typing import List, Optional
from pydantic import BaseModel, Field
from dataclasses import dataclass, field
import mlx_lm

from pokedex_agent.settings import Settings


@dataclass
class LanguageModelResult:
    """Represents the result from a language model inference."""

    answer: str
    thoughts: List[str] = field(default_factory=list)


class ModelConfig(BaseModel):
    """Generation configuration for MLX language models."""

    max_tokens: int = Field(
        default=1024,
        description="Maximum number of tokens to generate.",
    )

    verbose: bool = Field(
        default=False,
        description="Show generation details including timing and tokens/sec.",
    )

    class Config:
        """Pydantic configuration."""

        frozen = True
        validate_assignment = True


class LanguageModel:
    """Pure MLX language model wrapper."""

    def __init__(self, model_path: str, config: Optional[ModelConfig] = None):
        self.model_path = model_path
        self.config = config if config is not None else ModelConfig()
        self._model = None
        self._tokenizer = None
        self._load_model()

    def _load_model(self):
        """Load the MLX model and tokenizer.

        According to mlx_lm source:
        - model_config is for MODEL ARCHITECTURE, not generation params
        - Generation params go to mlx_lm.generate() instead
        """
        print(f"Loading model from: {self.model_path}")

        result = mlx_lm.load(
            path_or_hf_repo=self.model_path,
            lazy=False,
            return_config=False,
        )

        self._model, self._tokenizer = result  # type: ignore[misc]

        print("Model loaded successfully!")

    def invoke(self, prompt: str) -> str:
        """Generate a response from the model."""
        if self._model is None or self._tokenizer is None:
            raise ValueError("Model not loaded.")

        response = mlx_lm.generate(
            model=self._model,
            tokenizer=self._tokenizer,
            prompt=prompt,
            max_tokens=self.config.max_tokens,
            verbose=self.config.verbose,
        )

        return response


_language_model: Optional[LanguageModel] = None


def get_language_model() -> LanguageModel:
    """Get or create a cached language model instance.

    Returns:
        LanguageModel instance ready for inference
    """
    global _language_model

    # Create and cache new model
    if _language_model is None:
        config = ModelConfig()
        _language_model = LanguageModel(
            model_path=Settings.load().model_path, config=config
        )

    return _language_model


def generate_response(prompt: str) -> LanguageModelResult:
    """Generate a response from the language model (stateless)."""
    model_output = _get_model_output(prompt)

    if model_output.is_structured:
        thoughts = _split_into_thoughts(model_output.think_content)
        answer = model_output.answer_content
    else:
        thoughts = []
        answer = model_output.text

    return LanguageModelResult(answer=answer.strip(), thoughts=thoughts)


@dataclass
class RawModelOutput:
    text: str
    is_structured: bool = False
    think_content: str = ""
    answer_content: str = ""


def _get_model_output(prompt: str) -> RawModelOutput:
    """Invoke model and categorize output."""
    model = get_language_model()
    full_response = model.invoke(prompt)

    # Check for structured format - only closing tag exists
    if "</think>" in full_response:
        # Split on closing tag to separate thinking from answer
        parts = full_response.split("</think>", 1)

        if len(parts) == 2:
            think_part = parts[0].strip()  # Everything before </think>
            answer_part = parts[1].strip()

            # No opening tag to remove - all content before </think> is thinking
            return RawModelOutput(
                text=full_response,
                is_structured=True,
                think_content=think_part,
                answer_content=answer_part,
            )

    return RawModelOutput(text=full_response, is_structured=False)


def _split_into_thoughts(text: str) -> list[str]:
    """Split text into individual thoughts using \n\n."""
    # Split by double newlines and clean
    thoughts = [t.strip() for t in text.split("\n\n") if t.strip()]

    # If no double newlines found, try splitting by single newlines
    if not thoughts and "\n" in text:
        thoughts = [t.strip() for t in text.split("\n") if t.strip()]

    return thoughts
