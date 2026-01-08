from typing import List, Optional
from pydantic import BaseModel, Field
from dataclasses import dataclass, field
import mlx_lm
from mlx_lm.sample_utils import make_sampler

from pokedex_agent.settings import Settings


@dataclass
class LanguageModelResult:
    """Represents the result from a language model inference."""

    answer: str
    thoughts: List[str] = field(default_factory=list)


@dataclass
class RawModelOutput:
    text: str
    is_structured: bool = False
    think_content: str = ""
    answer_content: str = ""


class ModelConfig(BaseModel):
    """Configuration optimized for DeepSeek R1 Distill Llama 8B."""

    temperature: float = Field(
        default=0.6,
        ge=0.5,
        le=0.7,
        description=(
            "Sampling temperature for DeepSeek R1. "
            "DeepSeek officially recommends 0.5-0.7 range (0.6 is optimal). "
            "Lower values (0.5): More deterministic, factual reasoning. "
            "Higher values (0.7): More diverse reasoning paths. "
            "WARNING: Values outside 0.5-0.7 may cause endless repetitions or incoherent outputs."
        ),
    )

    max_tokens: int = Field(
        default=8192,
        description=(
            "Maximum response length for DeepSeek R1. "
            "DeepSeek R1 models support up to 32,768 tokens. "
            "Recommended: 2048-8192 for typical reasoning tasks. "
            "R1 models generate extended chain-of-thought reasoning, so higher limits are beneficial."
        ),
    )

    top_p: float = Field(
        default=0.95,
        ge=0.0,
        le=1.0,
        description=(
            "Nucleus sampling (top-p) parameter. "
            "DeepSeek officially uses 0.95 for benchmarks. "
            "This controls the cumulative probability threshold for token selection. "
            "Range 0.9-0.95 recommended for reasoning models."
        ),
    )

    top_k: int = Field(
        default=0,
        description=(
            "Top-K sampling limit. "
            "Set to 0 to disable (recommended for DeepSeek R1). "
            "When 0, relies on top_p for sampling control. "
            "DeepSeek's official configuration does not use top_k."
        ),
    )

    min_p: float = Field(
        default=0.0,
        ge=0.0,
        le=1.0,
        description=(
            "Min-p sampling: dynamic threshold scaled by top token probability. "
            "Unlike top-p (fixed threshold), min-p adapts based on model confidence. "
            "When top token has high probability (confident), threshold is higher (conservative). "
            "When top token has low probability (uncertain), threshold is lower (exploratory). "
            "Recommended values: 0.05-0.1 for general use, 0.0 to disable. "
            "Note: Research shows mixed results vs traditional top-p sampling. "
            "For DeepSeek R1, default 0.0 (disabled) works well with top_p=0.95."
        ),
    )

    min_tokens_to_keep: int = Field(
        default=1,
        ge=1,
        description=(
            "Minimum tokens to keep during sampling regardless of probabilities. "
            "Prevents sampling pool from becoming empty. "
            "Default of 1 ensures at least one token is always available. "
            "Rarely needs adjustment - acts as a safety mechanism."
        ),
    )

    streaming: bool = Field(
        default=False,
        description=(
            "Enable token-by-token streaming. "
            "Useful for real-time display of long reasoning chains. "
            "DeepSeek R1 generates extended CoT, so streaming can improve UX."
        ),
    )

    verbose: bool = Field(
        default=True,
        description=(
            "Show generation details including timing and tokens/sec. "
            "Useful for performance monitoring and debugging."
        ),
    )

    class Config:
        """Pydantic configuration."""

        frozen = True
        validate_assignment = True


class LanguageModel:
    """MLX language model wrapper optimized for DeepSeek R1."""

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

        result = mlx_lm.load(
            path_or_hf_repo=self.model_path,
            lazy=False,
            return_config=False,
        )

        self._model, self._tokenizer = result  # type: ignore[misc]

    def _invoke(self, prompt: str) -> str:
        """Generate a response from the model."""
        if self._model is None or self._tokenizer is None:
            raise ValueError("Model not loaded.")

        # Create sampler with all sampling parameters
        # Note: MLX's make_sampler handles temperature, top_p, min_p, top_k
        sampler = make_sampler(
            temp=self.config.temperature,
            top_p=self.config.top_p,
            min_p=self.config.min_p,
            min_tokens_to_keep=self.config.min_tokens_to_keep,
            top_k=self.config.top_k,
        )

        response = mlx_lm.generate(
            model=self._model,
            tokenizer=self._tokenizer,
            prompt=prompt,
            max_tokens=self.config.max_tokens,
            verbose=self.config.verbose,
            sampler=sampler,
        )

        return response

    def generate_response(self, prompt: str) -> LanguageModelResult:
        """Generate a response from the language model."""
        model_output = self._get_model_output(prompt)

        if model_output.is_structured:
            thoughts = self._split_into_thoughts(model_output.think_content)
            answer = model_output.answer_content
        else:
            thoughts = []
            answer = model_output.text

        return LanguageModelResult(answer=answer.strip(), thoughts=thoughts)

    def _get_model_output(self, prompt: str) -> "RawModelOutput":
        """Invoke model and categorize output."""
        full_response = self._invoke(prompt)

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

    def _split_into_thoughts(self, text: str) -> list[str]:
        """Split text into individual thoughts using \n\n."""
        # Split by double newlines and clean
        thoughts = [t.strip() for t in text.split("\n\n") if t.strip()]

        # If no double newlines found, try splitting by single newlines
        if not thoughts and "\n" in text:
            thoughts = [t.strip() for t in text.split("\n") if t.strip()]

        return thoughts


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
