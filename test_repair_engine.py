from explainable_apr.llm.client import LLMClient
from explainable_apr.llm.mock_backend import MockBackend
from explainable_apr.repair.repair_engine import RepairEngine


def main():
    buggy_code = """def add(a, b):
    return a - b
"""

    client = LLMClient(backend=MockBackend())
    repair_engine = RepairEngine(client)

    prompt = repair_engine.build_prompt(buggy_code)

    assert "def add(a, b)" in prompt

    response = repair_engine.generate_repair(buggy_code)

    assert isinstance(response, str)
    assert response

    print("RepairEngine mock test passed.")


if __name__ == "__main__":
    main()