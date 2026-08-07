"""
High-level client for language-model generation.

The rest of the application communicates with LLMClient rather than using
a specific inference framework directly.
"""

from explainable_apr.config.settings import (
    MAX_NEW_TOKENS,
    TEMPERATURE,
    TOP_P,
)

from explainable_apr.llm.backend import GenerationBackend

class LLMClient:
    """Provide a stable interface for generating text with an LLM."""

    def __init__(self, backend: GenerationBackend) -> None:
        """
        Initialize the client.

        Parameters
        ----------
        backend:
            Concrete generation backend, such as MockBackend or VLLMBackend.
        """
        self._backend = backend

    def generate(
        self,
        prompt: str,
        *,
        temperature: float = TEMPERATURE,
        max_new_tokens: int = MAX_NEW_TOKENS,
        top_p: float = TOP_P,
    ) -> str:
        """
        Generate a model response for the supplied prompt.

        Raises
        ------
        TypeError
            If prompt is not a string.
        ValueError
            If prompt is empty.
        """

        if not isinstance(prompt, str):
            raise TypeError("Prompt must be a string.")

        cleaned_prompt = prompt.strip()

        if not cleaned_prompt:
            raise ValueError("Prompt must not be empty.")

        response = self._backend.generate(
            cleaned_prompt,
            temperature=temperature,
            max_new_tokens=max_new_tokens,
            top_p=top_p,
        )

        if not isinstance(response, str):
            raise TypeError("The model backend must return a string.")

        return response.strip()