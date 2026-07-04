from __future__ import annotations

import sys
from pathlib import Path
from typing import Dict, Any

import pandas as pd

# Allow running from repo root without installing package
sys.path.append(str(Path(__file__).resolve().parents[2]))
from common.utils import normalize_text, save_json, simple_confidence, route_manual_review

BASE_DIR = Path(__file__).parent
INPUT_PATH = BASE_DIR / "sample_input.csv"
OUTPUT_PATH = BASE_DIR / "outputs" / "poe_validation_results.json"


MOCK_OCR_BY_IMAGE = {
    "https://dummy.local/proof_001.jpg": "Acme Paints campaign CP1001 executed on 2026-06-01 near lat 12.97 long 77.59",
    "https://dummy.local/proof_003.jpg": "Fresh Mrt campaign CP2002 done on 2026-06-03 location captured",
    "https://dummy.local/proof_004.jpg": "Health Plus campaign CP3003 executed 2026-06-05",
}


def mock_ocr_extract(image_url: str) -> str:
    """Placeholder for Surya OCR / Chandra OCR integration."""
    return MOCK_OCR_BY_IMAGE.get(image_url, "")


def validate_poe_row(row: pd.Series, seen_image_urls: set[str]) -> Dict[str, Any]:
    submission_id = row["submission_id"]
    image_url = row["proof_image_url"]

    if image_url in seen_image_urls:
        return {
            "submission_id": submission_id,
            "status": "skipped_duplicate",
            "confidence": "high",
            "manual_review_required": False,
            "reason": "Same proof image URL already processed.",
        }
    seen_image_urls.add(image_url)

    if normalize_text(row["payment_status"]) != "paid":
        return {
            "submission_id": submission_id,
            "status": "skipped_unmapped_payment",
            "confidence": "high",
            "manual_review_required": False,
            "reason": "Payment status is not mapped/paid, so OCR processing is skipped.",
        }

    ocr_text = mock_ocr_extract(image_url)
    ocr_norm = normalize_text(ocr_text)

    brand_ok = normalize_text(row["expected_brand"]) in ocr_norm
    date_ok = normalize_text(row["expected_date"]) in ocr_norm
    campaign_ok = normalize_text(row["campaign_code"]) in ocr_norm
    location_present = "lat" in ocr_norm or "long" in ocr_norm or "location" in ocr_norm

    confidence = simple_confidence([brand_ok, date_ok, campaign_ok, location_present])
    has_conflict = not campaign_ok or not date_ok
    manual_review_required = route_manual_review(confidence, high_risk=True, has_conflict=has_conflict)

    if manual_review_required:
        status = "manual_review"
        reason = "One or more required OCR validation checks failed or evidence is not strong."
    else:
        status = "valid"
        reason = "Payment mapped and OCR fields matched expected brand/date/campaign/location evidence."

    return {
        "submission_id": submission_id,
        "campaign_code": row["campaign_code"],
        "society_id": row["society_id"],
        "status": status,
        "confidence": confidence,
        "manual_review_required": manual_review_required,
        "checks": {
            "brand_ok": brand_ok,
            "date_ok": date_ok,
            "campaign_ok": campaign_ok,
            "location_present": location_present,
        },
        "evidence": ocr_text,
        "reason": reason,
    }


def main() -> None:
    df = pd.read_csv(INPUT_PATH)
    seen_image_urls: set[str] = set()
    results = [validate_poe_row(row, seen_image_urls) for _, row in df.iterrows()]
    save_json(results, OUTPUT_PATH)
    print(f"Wrote {len(results)} POE validation rows to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
