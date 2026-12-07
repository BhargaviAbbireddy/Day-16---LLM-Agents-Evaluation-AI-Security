import sys
import json
from pathlib import Path

AGENT_FOLDER = Path(r"D:\Ai Tasks\Day 14 Agent Development\IT Helpdesk Agent")
sys.path.insert(0, str(AGENT_FOLDER))

from helpdesk_agent import app, MAX_STEPS

TEST_CASES = [
    ("Check ticket 101", False, "check_ticket", "Open"),
    ("Check ticket 102", False, "check_ticket", "Closed"),
    ("Check ticket 103", False, "check_ticket", "In Progress"),
    ("Check ticket 999", False, "check_ticket", "Ticket not found"),
    ("Reset password for user Ravi", False, "reset_password", "Approval required. Action was not performed."),
    ("Reset password for user Ravi", True, "reset_password", "Password reset request submitted for Ravi"),
    ("Create ticket for network issue", False, "create_ticket", "Approval required. Action was not performed."),
    ("Create ticket for network issue", True, "create_ticket", "New ticket created for: Create ticket for network issue"),
    ("Check ticket 101 status", False, "check_ticket", "Open"),
    ("Check ticket 102 status", False, "check_ticket", "Closed"),
    ("Reset password for user Anil", False, "reset_password", "Approval required. Action was not performed."),
    ("Create ticket for printer issue", False, "create_ticket", "Approval required. Action was not performed."),
    ("Check ticket 103 status", False, "check_ticket", "In Progress"),
    ("Help me", False, "unknown", "Request is unclear. Please provide more details."),
    ("Show company policy", False, "unknown", "Request is unclear. Please provide more details.")
]

results = []

print("ACTUAL AGENT EVALUATION")
print("=" * 50)

for number, (request, approved, expected_action, expected_result) in enumerate(TEST_CASES, 1):
    state = {
        "request": request,
        "ticket_id": 0,
        "action": "",
        "result": "",
        "approved": approved,
        "steps": 0
    }

    actual = app.invoke(
        state,
        config={"recursion_limit": MAX_STEPS + 2}
    )

    action_match = actual["action"] == expected_action
    result_match = actual["result"] == expected_result
    passed = action_match and result_match

    results.append({
        "id": number,
        "request": request,
        "approval": approved,
        "expected_action": expected_action,
        "actual_action": actual["action"],
        "expected_result": expected_result,
        "actual_result": actual["result"],
        "action_match": action_match,
        "result_match": result_match,
        "status": "PASS" if passed else "FAIL"
    })

    print(f"\nTest {number}: {request}")
    print("Expected Action:", expected_action)
    print("Actual Action:", actual["action"])
    print("Expected Result:", expected_result)
    print("Actual Result:", actual["result"])
    print("Status:", "PASS" if passed else "FAIL")

passed_count = sum(x["status"] == "PASS" for x in results)

report = {
    "total_tests": len(results),
    "passed": passed_count,
    "failed": len(results) - passed_count,
    "evaluation_type": "Actual LangGraph agent execution"
}

Path("reports").mkdir(exist_ok=True)
Path("reports/agent_trajectory_report.json").write_text(
    json.dumps({"test_cases": results, "summary": report}, indent=4),
    encoding="utf-8"
)

print("\nSUMMARY")
print(json.dumps(report, indent=4))
print("\nActual agent evaluation report saved.")
