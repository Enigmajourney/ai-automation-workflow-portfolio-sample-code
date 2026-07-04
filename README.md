# AI Automation Workflow Portfolio — Sanitized Sample Code

This repository contains sanitized sample implementations for AI/LLM automation workflows. The code is not production company code and does not include confidential data, API keys, internal URLs, real prompts, or proprietary business logic.

## Included workflows

1. **POE OCR Validation** — proof image OCR extraction, payment mapping, validation rules, exception queue, dashboard-ready output.
2. **WhatsApp Complaint Analytics** — LangGraph-style multi-step workflow for sentiment, complaint category, urgency, evidence validation, and manual review routing.
3. **Agreement Validation** — OCR + YOLO-style object detection validation for agreement documents and authenticity markers.
4. **Sales Pitch Analysis** — Whisper-style transcript input + Gemini/LLM-style evaluation of pitch quality, objection handling, clarity, and coaching recommendations.

## Why this is sanitized

The original production workflows involve internal business data, HR/interview information, society complaints, proof images, payment/audit data, and company documents. This repository demonstrates workflow design, validation logic, prompt structure, dummy inputs/outputs, and sample implementation without exposing confidential information.

## How to run

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate

pip install -r requirements.txt
```

Run individual workflows:

```bash
python workflows/poe_ocr_validation/main.py
python workflows/whatsapp_complaint_analytics_langgraph/main.py
python workflows/agreement_validation_ocr_yolo/main.py
python workflows/sales_pitch_analysis_whisper_gemini/main.py
```

Each script uses mock AI/OCR outputs so it can run without API keys.

## Core design pattern

```text
Input data
  -> Preprocessing
  -> AI / OCR / LLM / Rule logic
  -> Structured output
  -> Validation layer
  -> Exception queue / manual review
  -> Dashboard-ready output
  -> Feedback loop
```

## Tools represented

- Python
- Pandas
- OCR pipeline design
- YOLO/object detection workflow design
- Whisper-style transcription workflow
- Gemini/LLM-style prompt workflow
- LangChain/RAG-style business intelligence design
- LangGraph-style branching and validation design
- JSON structured outputs
- Evaluation harness and manual review routing
