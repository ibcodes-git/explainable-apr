"""Language-model integration package."""

from explainable_apr.llm.client import LLMClient
from explainable_apr.llm.mock_backend import MockBackend

__all__ = [
    "LLMClient",
    "MockBackend",
]