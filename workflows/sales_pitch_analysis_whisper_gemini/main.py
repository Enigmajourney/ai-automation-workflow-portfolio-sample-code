from __future__ import annotations

import sys
from pathlib import Path
from typing import Dict, Any

sys.path.append(str(Path(__file__).resolve().parents[2]))
from common.utils import normalize_text, save_json

BASE_DIR = Path(__file__).parent
TRANSCRIPT_PATH = BASE_DIR / "sample_transcript.txt"
OUTPUT_PATH = BASE_DIR / "outputs" / "sales_pitch_analysis_result.json"


def mock_whisper_transcribe(audio_path: str | None = None) -> str:
    """Placeholder for Whisper Large transcription. Uses dummy transcript for portfolio."""
    return TRANSCRIPT_PATH.read_text(encoding="utf-8")


def evaluate_pitch_with_rules(transcript: str) -> Dict[str, Any]:
    """Placeholder for Gemini/LLM pitch evaluation using simple transparent rules."""
    text = normalize_text(transcript)

    asked_discovery = "facing issues" in text or "understand" in text
    handled_support_objection = "support is slow" in text and "i understand" in text
    pricing_discussed = "pricing" in text
    follow_up_done = "follow up" in text or "send the details" in text
    demo_suggested = "demo" in text

    score = 5
    score += 1 if asked_discovery else 0
    score += 1 if handled_support_objection else 0
    score += 1 if pricing_discussed else 0
    score += 1 if follow_up_done else 0
    score += 1 if demo_suggested else 0
    score = min(score, 10)

    gaps = []
    recommendations = []
    if asked_discovery:
        strengths = ["Opened with a business problem and asked a discovery question"]
    else:
        strengths = []
        gaps.append("Discovery questions were weak")
        recommendations.append("Ask more open-ended questions about current process, pain, and decision criteria")

    if handled_support_objection:
        strengths.append("Acknowledged customer support concern")
    else:
        gaps.append("Could handle customer objection more clearly")

    if pricing_discussed:
        gaps.append("Pricing explanation was generic and could be tied better to value")
        recommendations.append("Explain pricing with value, ROI, and package options")

    if follow_up_done:
        strengths.append("Closed with a clear follow-up action")
    else:
        gaps.append("No clear next step captured")
        recommendations.append("Always close with demo date, follow-up time, or next action")

    if not recommendations:
        recommendations.append("Continue improving discovery depth and value articulation")

    return {
        "overall_score": score,
        "opening_quality": "medium",
        "discovery_quality": "medium" if asked_discovery else "low",
        "objection_handling": "medium" if handled_support_objection else "low",
        "closing_quality": "good" if follow_up_done else "low",
        "strengths": strengths,
        "gaps": gaps,
        "training_recommendations": recommendations,
        "evidence_summary": "Evaluation is based only on the provided dummy transcript.",
        "manual_review_required": False,
    }


def main() -> None:
    transcript = mock_whisper_transcribe()
    result = evaluate_pitch_with_rules(transcript)
    save_json(result, OUTPUT_PATH)
    print(f"Wrote sales pitch analysis result to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
