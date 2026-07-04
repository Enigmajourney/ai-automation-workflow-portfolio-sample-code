from __future__ import annotations

import sys
from pathlib import Path
from typing import Dict, Any, List

import pandas as pd

sys.path.append(str(Path(__file__).resolve().parents[2]))
from common.utils import normalize_text, load_json, save_json, simple_confidence, route_manual_review

BASE_DIR = Path(__file__).parent
INPUT_PATH = BASE_DIR / "sample_input.csv"
DETECTIONS_PATH = BASE_DIR / "yolo_detections_dummy.json"
OUTPUT_PATH = BASE_DIR / "outputs" / "agreement_validation_results.json"


MOCK_OCR_TEXT = {
    "AGR001": "Agreement between ABC Realty and NoBrokerHood dated 2026-06-01. Signed and stamped.",
    "AGR002": "Agreement between XYZ Builders and NoBrokerHood dated 2026-06-02. Signature visible.",
    "AGR003": "Agreement with Prime Estates dated 2026-06-03. Company name not clear.",
}

REQUIRED_MARKERS = ["company_logo", "signature", "stamp"]
MIN_OBJECT_CONFIDENCE = 0.70


def mock_ocr_extract(agreement_id: str) -> str:
    """Placeholder for Surya OCR / Chandra OCR integration."""
    return MOCK_OCR_TEXT.get(agreement_id, "")


def get_detected_markers(detections: List[Dict[str, Any]]) -> Dict[str, bool]:
    detected = {marker: False for marker in REQUIRED_MARKERS}
    for det in detections:
        label = det.get("label")
        confidence = float(det.get("confidence", 0))
        if label in detected and confidence >= MIN_OBJECT_CONFIDENCE:
            detected[label] = True
    return detected


def validate_agreement(row: pd.Series, detections_by_id: Dict[str, Any]) -> Dict[str, Any]:
    agreement_id = row["agreement_id"]
    ocr_text = mock_ocr_extract(agreement_id)
    ocr_norm = normalize_text(ocr_text)

    party_ok = normalize_text(row["expected_party"]) in ocr_norm
    company_ok = normalize_text(row["expected_company"]) in ocr_norm
    date_ok = normalize_text(row["expected_date"]) in ocr_norm

    detections = detections_by_id.get(agreement_id, [])
    markers = get_detected_markers(detections)
    markers_ok = all(markers.values())

    confidence = simple_confidence([party_ok, company_ok, date_ok, markers_ok])
    has_conflict = not company_ok or not date_ok
    manual_review_required = route_manual_review(confidence, high_risk=True, has_conflict=has_conflict)

    if manual_review_required:
        status = "manual_review"
        missing = [m for m, ok in markers.items() if not ok]
        reason = f"Agreement needs review. Missing/low-confidence markers: {missing}."
    else:
        status = "valid"
        reason = "OCR fields and required YOLO visual markers matched expected values."

    return {
        "agreement_id": agreement_id,
        "status": status,
        "confidence": confidence,
        "manual_review_required": manual_review_required,
        "checks": {
            "party_ok": party_ok,
            "company_ok": company_ok,
            "date_ok": date_ok,
            "markers": markers,
        },
        "evidence": {
            "ocr_text": ocr_text,
            "yolo_detections": detections,
        },
        "reason": reason,
    }


def main() -> None:
    df = pd.read_csv(INPUT_PATH)
    detections_by_id = load_json(DETECTIONS_PATH)
    results = [validate_agreement(row, detections_by_id) for _, row in df.iterrows()]
    save_json(results, OUTPUT_PATH)
    print(f"Wrote {len(results)} agreement validation rows to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
