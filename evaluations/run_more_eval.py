import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

import rag

rag.ingest()

questions = [
    "When should emergency leave be informed to the manager?",
    "Who should receive annual leave requests?",
    "Are employees required to attend online meetings?",
    "Can confidential company information be shared publicly?",
    "Who handles password reset requests?",
    "Does every support ticket receive a unique ID?",
    "Can employees work from home without manager approval?",
    "What should employees do when they have a critical system issue?",
    "How many sick leaves are available to employees?",
    "What is the company's internet reimbursement policy?"
]

for i, question in enumerate(questions, start=11):
    print(f"\nTEST CASE {i}")
    print("QUESTION:", question)
    print("OUTPUT:", rag.answer(question))
    print("-" * 50)
