"""
Main entry point for the Explainable APR prototype.
"""

from explainable_apr.config.settings import (
    MODEL_BACKEND,
    MODEL_ID,
    create_project_directories,
)
from explainable_apr.llm import LLMClient, MockBackend, QwenBackend
from explainable_apr.utils.logger import setup_logger


def main() -> None:
    """Run a small local test of the LLM interface."""

    create_project_directories()
    logger = setup_logger()

    logger.info("Starting Explainable APR prototype")
    logger.info("Configured model: %s", MODEL_ID)
    logger.info("Configured backend: %s", MODEL_BACKEND)

    if MODEL_BACKEND == "mock":
        backend = MockBackend()
    elif MODEL_BACKEND == "qwen":
        backend = QwenBackend()
    else:
        raise ValueError(f"Unsupported MODEL_BACKEND: {MODEL_BACKEND}")
    
    client = LLMClient(backend)

    response = client.generate(
        "Explain what an automated program repair system does."
    )

    print("\nGenerated response:")
    print(response)

    logger.info("LLM interface test completed successfully")


if __name__ == "__main__":
    main()