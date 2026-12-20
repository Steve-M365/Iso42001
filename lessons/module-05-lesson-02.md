# Module 5, Lesson 2 — Internal Audit of the AIMS

## Learning outcome
Plan an internal audit programme for an AI management system that tests
controls in operation, not just documents on a shelf.

## Script
Internal audit is where your AI management system proves it is real.
ISO 42001 expects planned internal audits at set intervals, with criteria,
scope, competent auditors and results reported to management. The trap is
auditing paperwork: policy exists, register exists, training records
exist. All useful, none sufficient. A good AIMS audit follows one AI use
case end to end. Start at intake: was the risk tier justified? Follow the
data: where did it come from, who approved its use, how is quality
checked? Follow a decision: can you reconstruct what the system produced,
what the human did, and what was logged? Follow a change: when the vendor
updated the model, who assessed the impact and who approved release?
Follow an incident: was it detected, escalated, fixed and learned from?
That single thread tests leadership, planning, operation and improvement
in one pass. Auditors must be objective. In a small team, that may mean
second line, a peer from another area, or external support, but never the
person who built the control marking their own work. Findings need owners
and due dates, and repeat findings should escalate. Close the loop by
feeding results into management review, which is our next lesson. Audit
is not a hunt for blame. It is how first line finds weak controls before
a regulator, an auditor or a member does.

## Key points
- Audit one use case end to end: intake, data, decision, change, incident
- Auditors must be objective; never mark your own controls
- Findings need owners, due dates and escalation for repeats

## Artefact
AI KRI register and dashboard template (templates/ai-kri-register.md) —
audit findings feed the same register.

## Quiz (original)
1. What is the strongest internal audit test of an AIMS control?
   A) Confirming the policy was approved last year
   B) Tracing one AI decision from intake to logged human action
   C) Counting how many staff completed training
   D) Checking the vendor has a marketing whitepaper
   Answer: B.
2. Who should audit an AI control?
   A) The person who designed and operates it
   B) The vendor who sold the platform
   C) A competent person independent of the control's operation
   D) Nobody, if KRIs are green
   Answer: C.
