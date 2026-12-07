import sys
import json
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

import rag

DATASET_PATH = PROJECT_ROOT / "evaluations" / "rag_eval_dataset.json"
REPORT_PATH = PROJECT_ROOT / "reports" / "rag_30_eval_outputs.txt"

with open(DATASET_PATH, "r", encoding="utf-8") as file:
    dataset = json.load(file)

rag.ingest()

results = []

for item in dataset:
    question = item["question"]
    output = str(rag.answer(question))

    results.append({
        "id": item["id"],
        "question": question,
        "expected": item["expected"],
        "human_label": item["human_label"],
        "rag_output": output
    })

    print(f"\nTEST CASE {item['id']}")
    print("QUESTION:", question)
    print("EXPECTED:", item["expected"])
    print("HUMAN LABEL:", item["human_label"])
    print("RAG OUTPUT:", output)
    print("-" * 60)

with open(REPORT_PATH, "w", encoding="utf-8") as file:
    for item in results:
        file.write(f"\nTEST CASE {item['id']}\n")
        file.write(f"QUESTION: {item['question']}\n")
        file.write(f"EXPECTED: {item['expected']}\n")
        file.write(f"HUMAN LABEL: {item['human_label']}\n")
        file.write(f"RAG OUTPUT: {item['rag_output']}\n")
        file.write("-" * 60 + "\n")

print(f"\nTotal evaluated: {len(results)}")
print("Report saved:", REPORT_PATH)
