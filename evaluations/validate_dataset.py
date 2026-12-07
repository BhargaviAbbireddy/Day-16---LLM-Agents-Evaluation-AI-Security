import json
from pathlib import Path

path = Path(__file__).resolve().parent / "rag_eval_dataset.json"
dataset = json.loads(path.read_text(encoding="utf-8"))

assert len(dataset) == 30, "Expected exactly 30 test cases"

ids = [item["id"] for item in dataset]
assert len(ids) == len(set(ids)), "Duplicate test case IDs found"

for item in dataset:
    assert all(key in item for key in ["id", "question", "expected", "human_label"])
    assert item["human_label"] in ["PASS", "FAIL"]

pass_count = sum(item["human_label"] == "PASS" for item in dataset)
fail_count = sum(item["human_label"] == "FAIL" for item in dataset)

print("RAG DATASET VALIDATION")
print("----------------------")
print("Total test cases:", len(dataset))
print("PASS labels:", pass_count)
print("FAIL labels:", fail_count)
print("Unique IDs: Verified")
print("Dataset validation: PASSED")
