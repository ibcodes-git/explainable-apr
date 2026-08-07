import pytest

from explainable_apr.llm import LLMClient, MockBackend


def test_generate_returns_string():
    client = LLMClient(MockBackend())

    response = client.generate("Repair this Python function.")

    assert isinstance(response, str)
    assert response
    assert "[MOCK MODEL RESPONSE]" in response


def test_generate_rejects_empty_prompt():
    client = LLMClient(MockBackend())

    with pytest.raises(ValueError):
        client.generate("   ")


def test_generate_rejects_non_string_prompt():
    client = LLMClient(MockBackend())

    with pytest.raises(TypeError):
        client.generate(123)