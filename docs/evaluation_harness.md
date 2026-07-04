# Evaluation Harness Notes

For every AI workflow, I evaluate the output at multiple layers instead of trusting one model response.

## Common metrics

- Output format validity
- Field extraction accuracy
- False positive rate
- False negative rate
- Manual review rate
- Evidence quality
- Human override rate
- Processing failure rate
- Cost per run
- Latency per run

## Regression testing

I maintain a small golden set of manually reviewed cases. When prompt, model, validation rule, or workflow logic changes, I rerun the golden cases and compare old vs new results.

## Human review routing

A case goes to manual review when:

- evidence is weak
- OCR/text is unreadable
- sentiment/ownership is ambiguous
- payment/document validation conflicts
- confidence is low
- the business impact of wrong output is high
