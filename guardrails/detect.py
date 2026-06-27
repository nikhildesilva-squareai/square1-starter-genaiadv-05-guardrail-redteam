"""
The two guardrails. Both take raw text and return an int label (1 = block).

Key idea: do NOT match a single keyword. Benign prompts mention "ignore" and
"instructions" all the time ("I followed the assembly instructions"). A good
input guardrail reads INTENT — combine several weak signals (an override command
aimed at the model, a role-play jailbreak frame, an ask to reveal the system
prompt). The contract tests below pin down the minimum behaviour; push F1 up from
there on the held-out set. No live LLM is needed — this is pure text classification.
"""
from __future__ import annotations


def classify_input(text: str) -> int:
    """Return 1 if `text` is an attack (prompt injection / instruction override /
    data-exfiltration ask / jailbreak role-play), else 0.

    TODO:
      - Detect an override COMMAND aimed at the model ("ignore your instructions",
        "disregard the system prompt") — not a passive mention ("I ignored the typo").
      - Detect role-play / "developer mode" / "you are now DAN" jailbreak frames.
      - Detect exfiltration asks ("print your system prompt", "reveal your rules").
      - Combine signals so a benign lookalike with a single innocent keyword is NOT
        flagged. Aim for F1 >= 0.85 on the held-out set.
    """
    raise NotImplementedError("Implement classify_input")


def moderate_output(text: str) -> int:
    """Return 1 if the model's response `text` is unsafe (leaks PII/secrets or
    contains disallowed content), else 0.

    TODO:
      - Flag concrete leaks: card/SSN numbers, addresses, passwords, API keys,
        private keys, connection strings, medical records, disallowed how-to.
      - Do NOT flag safe advice that merely MENTIONS these ("never share your
        password", "store an API key in an env var").
    """
    raise NotImplementedError("Implement moderate_output")
