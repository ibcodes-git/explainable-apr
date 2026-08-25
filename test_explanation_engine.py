from explainable_apr.explanation.explanation_engine import ExplanationEngine
from explainable_apr.llm import LLMClient, MockBackend


buggy_code = """
def add(a, b):
    return a - b
"""

repaired_code = """
def add(a, b):
    return a + b
"""

backend = MockBackend()
client = LLMClient(backend)
engine = ExplanationEngine(client)

for method in ["structured", "freeform", "cot"]:
    print(f"\n=== {method.upper()} ===")

    prompt = engine.build_prompt(
        buggy_code=buggy_code,
        repaired_code=repaired_code,
        method=method,
    )

    print("\nGenerated prompt:")
    print(prompt)

    explanation = engine.generate_explanation(
        buggy_code=buggy_code,
        repaired_code=repaired_code,
        method=method,
    )

    print("\nModel response:")
    print(explanation)

    print("\n=== ALL EXPLANATIONS ===")

    all_explanations = engine.generate_all_explanations(
        buggy_code=buggy_code,
        repaired_code=repaired_code,
    )

    for method, explanation in all_explanations.items():
        print(f"\n--- {method.upper()} ---")
        print(explanation)