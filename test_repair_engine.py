from explainable_apr.llm import LLMClient, QwenBackend
from explainable_apr.repair.repair_engine import RepairEngine


buggy_code = """
def add(a, b):
    return a - b
"""

backend = QwenBackend()
client = LLMClient(backend)
repair_engine = RepairEngine(client)

prompt = repair_engine.build_prompt(buggy_code)

print("=== GENERATED REPAIR PROMPT ===")
print(prompt)

print("\n=== MODEL RESPONSE ===")
print(repair_engine.generate_repair(buggy_code))