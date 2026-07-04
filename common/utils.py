from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any, Dict, List


def normalize_text(value: Any) -> str:
    """Basic normalization used across OCR/LLM workflows."""
    if value is None:
        return ""
    text = str(value).strip().lower()
    text = re.sub(r"\s+", " ", text)
    return text


def save_json(data: Any, path: str | Path) -> None:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")


def load_json(path: str | Path) -> Any:
    return json.loads(Path(path).read_text(encoding="utf-8"))


def simple_confidence(required_checks: List[bool]) -> str:
    """Return a simple confidence label based on validation pass count."""
    if not required_checks:
        return "low"
    score = sum(required_checks) / len(required_checks)
    if score >= 0.85:
        return "high"
    if score >= 0.60:
        return "medium"
    return "low"


def route_manual_review(confidence: str, high_risk: bool, has_conflict: bool) -> bool:
    """Generic manual review routing rule."""
    if has_conflict:
        return True
    if high_risk and confidence != "high":
        return True
    if confidence == "low":
        return True
    return False
