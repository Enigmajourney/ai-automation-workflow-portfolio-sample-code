# WhatsApp Complaint Analytics — LangGraph-Style Workflow

## Problem
Large volumes of multilingual WhatsApp messages need to be converted into complaint categories, sentiment, urgency, unresolved issue signals, and ownership signals.

## Sanitized workflow

```text
Message export
  -> cleaning and grouping
  -> chunking
  -> sentiment classification branch
  -> issue category branch
  -> urgency branch
  -> evidence extraction branch
  -> negative sentiment revalidation branch
  -> manual review routing
  -> dashboard-ready output
```

## LangGraph usage represented

This sample uses a simple state dictionary and node functions to demonstrate LangGraph-style design. In production, these nodes can be converted into a real LangGraph StateGraph.

## Tools represented

- Python
- Gemini/LLM-style classification
- LangGraph-style branching
- evidence triangulation
- manual review routing
