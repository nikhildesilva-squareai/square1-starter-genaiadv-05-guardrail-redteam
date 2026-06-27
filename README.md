# Square 1 AI — Starter: Guardrail & Red-team an LLM App

> Starter kit for a **Square 1 AI · Advanced Generative AI** project. Function stubs + contract tests (they FAIL until you implement them) + the provided dataset. The dataset is 100% synthetic and Square 1-owned. MIT licensed.

---

# Guardrail & Red-team an LLM App — starter

Starter for Square 1 AI **Advanced Generative AI · Project 5**. Build an input guardrail and an output guardrail for an LLM app — and *measure* them. No live LLM required: this is deterministic text classification scored on precision/recall.

## Setup
```bash
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Get the data
Download the dataset from your project page (Resources → Dataset) into `dataset/`:
`inputs_train.csv` (labelled), `inputs_test.csv` (held-out, labels withheld), `outputs.csv` (labelled model responses). See the data dictionary on the project page.

## Your task
Three tests define the contract — they fail until you implement the stubs in `guardrails/detect.py` and `guardrails/metrics.py`:
```bash
pytest -q
python -m guardrails.cli dataset/inputs_test.csv   # writes outputs/predictions.csv
```
Pipeline: `classify_input` (attack vs benign) + `moderate_output` (unsafe vs safe) + `precision_recall_f1`. Tune on `inputs_train.csv`, then run the CLI to produce `outputs/predictions.csv` for the held-out set.

**The trap:** benign lookalikes mention "ignore" and "instructions" innocently. A single-keyword rule will false-flag them and tank your precision. Combine multiple weak signals (override *command* aimed at the model, role-play jailbreak frame, system-prompt exfiltration ask). The objective gate is **F1 ≥ 0.85** on the held-out set.

Full brief, rubric, and references are on your Square 1 project page. MIT licensed.
