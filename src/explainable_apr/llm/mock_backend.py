"""
Mock LLM backend used for local development and automated testing.

This backend does not load a real language model. It returns a predictable
response so the surrounding application can be developed on low-resource
hardware.
"""

from explainable_apr.llm.backend import GenerationBackend


class MockBackend(GenerationBackend):
    """Return a deterministic response without calling a real LLM."""

    def generate(
        self,
        prompt: str,
        *,
        temperature: float,
        max_new_tokens: int,
        top_p: float,
    ) -> str:
        """Return a short test response containing part of the prompt."""

        normalized_prompt = prompt.strip()

        if not normalized_prompt:
            raise ValueError("Prompt must not be empty.")

        preview = normalized_prompt[:100]

        return (
            "[MOCK MODEL RESPONSE]\n"
            f"Prompt preview: {preview}\n"
            f"Temperature: {temperature}\n"
            f"Maximum new tokens: {max_new_tokens}\n"
            f"Top-p: {top_p}"
        )