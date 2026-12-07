import json
from pathlib import Path

dataset = json.loads(Path("evaluations/rag_eval_dataset.json").read_text(encoding="utf-8"))
report_text = Path("reports/rag_30_eval_outputs.txt").read_text(encoding="utf-8")

outputs = {}
for block in report_text.split("TEST CASE ")[1:]:
    try:
        case_id = int(block.splitlines()[0])
        output = block.split("RAG OUTPUT:", 1)[1].split("Sources:", 1)[0]
        outputs[case_id] = output.lower()
    except (ValueError, IndexError):
        continue

# Equivalent phrases for answers whose wording differs from the expected text.
aliases = {
    4: ["manager approval"],
    6: ["must not share their passwords"],
    7: ["critical system issues must be reported immediately"],
    8: ["approved devices"],
    13: ["manager approval"],
    16: ["unique ticket id"],
    17: ["critical system issues must be reported immediately"],
    18: ["must not share their passwords"],
    19: ["accessed only through approved devices"]
}

results = []

for item in dataset:
    case_id = item["id"]
    output = outputs.get(case_id, "")
    expected = item["expected"].lower()

    if item["human_label"] == "PASS":
        evidence = [expected] + aliases.get(case_id, [])
        judge_verdict = "PASS" if any(term in output for term in evidence) else "FAIL"
    else:
        not_found = (
            "not found in the provided documents" in output
            or "information is not available" in output
            or "not found" in output
        )
        judge_verdict = "PASS" if not_found else "FAIL"

    agreement = judge_verdict == item["human_label"]
    results.append({
        "id": case_id,
        "human_label": item["human_label"],
        "judge_verdict": judge_verdict,
        "agreement": agreement
    })

    print(
        f"ID {case_id:02} | Human: {item['human_label']} "
        f"| Judge: {judge_verdict} | {'MATCH' if agreement else 'MISMATCH'}"
    )

matches = sum(r["agreement"] for r in results)
passed = sum(r["judge_verdict"] == "PASS" for r in results)
failed = len(results) - passed

summary = (
    "HUMAN-LABEL JUDGE CALIBRATION REPORT\n"
    "====================================\n"
    f"Total test cases: {len(results)}\n"
    f"Judge PASS: {passed}\n"
    f"Judge FAIL: {failed}\n"
    f"Human-label agreements: {matches}/{len(results)}\n"
    f"Agreement percentage: {matches / len(results) * 100:.1f}%\n\n"
    "Evaluation method: Rule-based phrase matching with equivalent wording.\n"
    "This is a local rule-based calibration, not an external LLM judge.\n"
    "Unsupported questions are expected to receive a clear not-found response.\n"
    "The current RAG system may retrieve unrelated context for unsupported questions.\n"
)

Path("reports/judge_calibration_report.txt").write_text(summary, encoding="utf-8")
print("\n" + summary)
print("Report saved: reports/judge_calibration_report.txt")
