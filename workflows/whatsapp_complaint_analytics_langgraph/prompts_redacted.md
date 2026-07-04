# Prompt Structure — Redacted

## Sentiment branch
```text
Classify the sentiment of the message using only the message text.
Return: positive / neutral / negative / unclear.
Do not infer beyond evidence.
```

## Issue category branch
```text
Classify the operational issue category.
Allowed categories: lift, security, maintenance, billing, housekeeping, parking, other, no_complaint.
```

## Evidence validation branch
```text
A previous branch marked this message as negative.
Check whether the raw message evidence supports negative sentiment.
If evidence is weak, mark manual_review_required = true.
```
