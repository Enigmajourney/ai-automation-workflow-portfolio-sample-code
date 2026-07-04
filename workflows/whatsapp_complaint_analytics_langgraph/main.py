from __future__ import annotations

import sys
from pathlib import Path
from typing import Dict, Any, TypedDict

import pandas as pd

sys.path.append(str(Path(__file__).resolve().parents[2]))
from common.utils import normalize_text, save_json

BASE_DIR = Path(__file__).parent
INPUT_PATH = BASE_DIR / "sample_input.csv"
OUTPUT_PATH = BASE_DIR / "outputs" / "whatsapp_analysis_results.json"


class MessageState(TypedDict, total=False):
    message_id: str
    society_id: str
    message_text: str
    cleaned_text: str
    issue_category: str
    sentiment: str
    urgency: str
    evidence: str
    evidence_strength: str
    manual_review_required: bool
    reason: str


def clean_message_node(state: MessageState) -> MessageState:
    state["cleaned_text"] = normalize_text(state["message_text"])
    return state


def issue_category_node(state: MessageState) -> MessageState:
    text = state["cleaned_text"]
    if "lift" in text or "elevator" in text:
        state["issue_category"] = "lift"
    elif "security" in text or "guard" in text or "gate" in text:
        state["issue_category"] = "security"
    elif "maintenance" in text or "due" in text:
        state["issue_category"] = "maintenance_query"
    else:
        state["issue_category"] = "other"
    return state


def sentiment_node(state: MessageState) -> MessageState:
    text = state["cleaned_text"]
    negative_keywords = ["not worked", "stuck", "again", "not available", "issue", "problem"]
    if any(keyword in text for keyword in negative_keywords):
        state["sentiment"] = "negative"
    elif "confirm" in text or "please" in text:
        state["sentiment"] = "neutral"
    else:
        state["sentiment"] = "unclear"
    return state


def urgency_node(state: MessageState) -> MessageState:
    text = state["cleaned_text"]
    if "elderly" in text or "stuck" in text or "night" in text:
        state["urgency"] = "high"
    elif state.get("sentiment") == "negative":
        state["urgency"] = "medium"
    else:
        state["urgency"] = "low"
    return state


def evidence_node(state: MessageState) -> MessageState:
    state["evidence"] = state["message_text"]
    text = state["cleaned_text"]
    if len(text) < 20:
        state["evidence_strength"] = "weak"
    elif state.get("sentiment") == "negative" and any(w in text for w in ["not", "stuck", "again"]):
        state["evidence_strength"] = "strong"
    else:
        state["evidence_strength"] = "medium"
    return state


def negative_sentiment_revalidation_node(state: MessageState) -> MessageState:
    """This mirrors a LangGraph validation node for sensitive outputs."""
    if state.get("sentiment") != "negative":
        state["manual_review_required"] = False
        state["reason"] = "No sensitive negative classification requiring revalidation."
        return state

    if state.get("evidence_strength") == "strong":
        state["manual_review_required"] = False
        state["reason"] = "Negative sentiment is supported by strong message evidence."
    else:
        state["manual_review_required"] = True
        state["reason"] = "Negative sentiment evidence is weak/medium; needs review before accountability use."
    return state


def run_graph(row: pd.Series) -> MessageState:
    """Simple graph runner. Can be replaced with LangGraph StateGraph in production."""
    state: MessageState = {
        "message_id": row["message_id"],
        "society_id": row["society_id"],
        "message_text": row["message_text"],
    }
    for node in [
        clean_message_node,
        issue_category_node,
        sentiment_node,
        urgency_node,
        evidence_node,
        negative_sentiment_revalidation_node,
    ]:
        state = node(state)
    return state


def main() -> None:
    df = pd.read_csv(INPUT_PATH)
    results = [run_graph(row) for _, row in df.iterrows()]
    save_json(results, OUTPUT_PATH)
    print(f"Wrote {len(results)} WhatsApp analysis rows to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
