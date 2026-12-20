# Module 5, Lesson 1 — Monitoring and Key Risk Indicators

## Learning outcome
Design a small set of AI key risk indicators that show whether controls
are working, with thresholds, owners and escalation paths.

## Script
Welcome to Module 5. So far you have planned and operated your AI
management system. Now comes the check phase: how do you know it is
working? ISO 42001 expects you to monitor, measure, analyse and evaluate
AI performance, and to decide in advance what you will measure, how, and
when. For a first-line leader, the practical tool is a short list of key
risk indicators, or KRIs. Keep it small. Five to eight indicators you
actually review beat thirty nobody reads. Start with quality: evaluation
scores against your test set, tracked over time, not as a one-off launch
number. Add human oversight: how often staff override or reject the AI
output. A rising override rate can mean the model is drifting, the data
has changed, or users have lost trust. Add drift itself: changes in input
patterns, output distribution or error types. Add cost: spend per query,
per case or per member interaction, against budget. Then add harm and
reliability signals: complaints, incidents, failed controls and overdue
actions. Every indicator needs four things: an owner, a threshold, a
review rhythm and an escalation path. Green, amber and red only help if
amber triggers a named action. Finally, record the results. In an audit,
a dated trend with decisions attached is evidence. A dashboard screenshot
with no actions is decoration. Next lesson: auditing the system itself.

## Key points
- Measure quality, oversight, drift, cost, harm and reliability
- Every KRI needs an owner, threshold, rhythm and escalation path
- Trends plus recorded decisions are evidence; dashboards alone are not

## Artefact
AI KRI register and dashboard template (templates/ai-kri-register.md).

## Quiz (original)
1. Staff override rates for an AI triage tool rise from 5% to 22% in a
   month. What is the best first response?
   A) Remove human oversight to restore efficiency
   B) Investigate drift, data change and user trust, and record actions
   C) Retrain the model immediately without analysis
   D) Lower the KRI threshold so it returns to green
   Answer: B.
2. Which set makes a KRI usable in an AIMS?
   A) Metric, colour and chart type
   B) Owner, threshold, review rhythm and escalation path
   C) Vendor, model name and licence cost
   D) Accuracy, latency and token count only
   Answer: B.
