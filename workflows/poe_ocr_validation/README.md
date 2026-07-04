# POE OCR Audit & Validation Pipeline

## Problem
Audit team receives proof-of-execution images. Manual validation is slow and limited.

## Sanitized workflow

```text
Google Form submissions
  -> duplicate removal
  -> payment mapping using campaign_code + society_id
  -> OCR extraction from proof image
  -> text normalization
  -> validation rules for brand/date/location/campaign
  -> manual review queue for unclear cases
  -> dashboard-ready output
```

## Tools represented

- Python
- OCR pipeline design
- validation rules
- manual review routing
- dashboard-ready JSON/CSV output

## Note
This sample uses mock OCR text. Production OCR can be done with Surya OCR, Chandra OCR, Google Vision, or other OCR engines.
