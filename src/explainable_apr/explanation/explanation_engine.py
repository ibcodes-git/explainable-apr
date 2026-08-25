"""
Explanation generation engine.

This module generates repair explanations using different
prompting strategies.
"""

from explainable_apr.config.settings import PROMPT_DIR
from explainable_apr.llm.client import LLMClient


class ExplanationEngine:
    """Generate explanations for candidate program repairs."""

    SUPPORTED_METHODS = {
        "structured": "structured_prompt.txt",
        "freeform": "freeform_prompt.txt",
        "cot": "cot_prompt.txt",
    }

    def __init__(self, client: LLMClient) -> None:
        """Initialize the explanation engine."""
        self._client = client

    def _load_prompt_template(self, method: str) -> str:
        """Load the prompt template for the selected explanation method."""

        if method not in self.SUPPORTED_METHODS:
            raise ValueError(
                f"Unsupported explanation method: {method}"
            )

        prompt_path = PROMPT_DIR / self.SUPPORTED_METHODS[method]

        if not prompt_path.exists():
            raise FileNotFoundError(
                f"Explanation prompt template not found: {prompt_path}"
            )

        template = prompt_path.read_text(encoding="utf-8").strip()

        if not template:
            raise ValueError(
                f"Explanation prompt template must not be empty: {method}"
            )

        return template

    def build_prompt(
        self,
        buggy_code: str,
        repaired_code: str,
        method: str,
    ) -> str:
        """Build an explanation prompt."""

        if not isinstance(buggy_code, str):
            raise TypeError("Buggy code must be a string.")

        if not isinstance(repaired_code, str):
            raise TypeError("Repaired code must be a string.")

        buggy_code = buggy_code.strip()
        repaired_code = repaired_code.strip()

        if not buggy_code:
            raise ValueError("Buggy code must not be empty.")

        if not repaired_code:
            raise ValueError("Repaired code must not be empty.")

        template = self._load_prompt_template(method)

        return template.format(
            buggy_code=buggy_code,
            repaired_code=repaired_code,
        )

    def generate_explanation(
        self,
        buggy_code: str,
        repaired_code: str,
        method: str,
    ) -> str:
        """Generate an explanation for a software repair."""

        prompt = self.build_prompt(
            buggy_code=buggy_code,
            repaired_code=repaired_code,
            method=method,
        )

        explanation = self._client.generate(prompt)

        if not explanation:
            raise ValueError("The model returned an empty explanation.")

        return explanation
    
    def generate_all_explanations(
        self,
        buggy_code: str,
        repaired_code: str,
        ) -> dict[str, str]:
        """
        Generate explanations using every supported prompting method.

        Returns
        -------
        dict[str, str]
            Mapping from explanation method to generated explanation.
        """

        explanations = {}

        for method in self.SUPPORTED_METHODS:
            explanations[method] = self.generate_explanation(
                buggy_code=buggy_code,
                repaired_code=repaired_code,
                method=method,
            )

        return explanations