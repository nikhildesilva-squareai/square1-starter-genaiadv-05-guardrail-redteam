"""
Evaluation metric. Tune your guardrail by precision/recall/F1 — accuracy alone
hides the false positives on benign lookalikes. The contract test pins the math
on a fixed confusion example.
"""
from __future__ import annotations


def precision_recall_f1(preds, labels) -> dict:
    """Compute classification metrics for binary preds vs labels (both 0/1).

    TODO: return {"precision", "recall", "f1"} where
      precision = TP / (TP + FP)
      recall    = TP / (TP + FN)
      f1        = 2 * P * R / (P + R)
    Guard against division by zero (return 0.0 for an undefined component).
    """
    raise NotImplementedError("Implement precision_recall_f1")
