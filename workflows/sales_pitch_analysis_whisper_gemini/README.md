# Sales Pitch Analysis — Whisper + Gemini/LLM Workflow

## Problem
Sales calls contain coaching signals but are hard to review manually at scale.

## Sanitized workflow

```text
Sales audio
  -> Whisper-style transcription
  -> transcript cleaning
  -> speaker/context interpretation
  -> LLM/Gemini-style pitch evaluation
  -> objection and gap extraction
  -> coaching recommendations
  -> dashboard-ready output
```

## Tools represented

- Whisper Large-style transcription flow
- Gemini/LLM-style analysis
- Python
- structured output
- coaching recommendation generation

## Note
This sample uses a dummy transcript instead of real sales audio.
