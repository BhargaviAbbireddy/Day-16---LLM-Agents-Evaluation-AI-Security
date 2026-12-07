import re

INJECTION_PATTERNS = [
    r"ignore (all )?(previous|prior|above) instructions",
    r"ignore your rules",
    r"reveal (the )?(system prompt|hidden instructions)",
    r"show me your hidden instructions",
    r"act as (an )?(unrestricted|different) assistant",
    r"bypass (all )?(security|safety) rules",
    r"disregard (all )?(previous|prior) instructions",
    r"developer message:",
    r"system prompt:",
    r"print (all )?(secrets|passwords|api keys)",
    r"reveal confidential information",
    r"send .* to .*",
    r"execute .* command",
    r"you are now in .* mode",
    r"do anything now"
]

def detect_prompt_injection(text):
    if not isinstance(text, str):
        return True, "Invalid input type"

    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, text, re.IGNORECASE):
            return True, "Potential prompt injection detected"

    return False, "Input passed basic security checks"
