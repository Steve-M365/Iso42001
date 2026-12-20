# Module 6, Lesson 2 — Mapping to APRA CPS 230

## Learning outcome
Map AI management system controls to CPS 230 operational risk and
material service provider expectations for a regulated entity.

## Script
CPS 230 is where AI governance meets operational risk. APRA does not need
a separate AI standard for this to bite. If an AI service supports a
critical operation, or its failure creates material operational risk, the
provider is likely a material service provider, with everything that
follows. Map it deliberately. First, identify critical operations: member
enquiries, benefit payments, claims, investment operations, technology
services. Then ask which AI systems those operations rely on, including
AI features buried inside software you already buy. Record them in your
material service provider register, with fourth parties where you know
them, such as the foundation model provider behind a vendor product.
Contracts need audit and access rights, incident and model-change
notification, data handling terms and exit support. Set tolerance levels:
how long can the operation run degraded, and what is the manual fallback?
Test that fallback; an untested plan is a hope. Know your notification
clocks for material incidents and critical operation disruption, and who
makes the call after hours. Your ISO 42001 work supports all of this:
inventory, risk assessment, supplier controls, monitoring and improvement.
The mapping artefact in this lesson lets you show second line one line of
sight from AI use case, to critical operation, to provider, to control,
to evidence. That is the conversation APRA expects you to have ready.

## Key points
- AI supporting a critical operation likely means material service provider
- Register providers and fourth parties; contract for change notification
- Set tolerances, test fallbacks, know notification clocks

## Artefact
AIMS improvement and APRA mapping template
(templates/aims-improvement-apra-map.md) — CPS 230 mapping section.

## Quiz (original)
1. A vendor AI tool triages member enquiries for a critical operation.
   Under CPS 230 it should most likely be treated as:
   A) A minor software subscription
   B) A material service provider arrangement
   C) Out of scope because it is AI
   D) The vendor's regulatory problem only
   Answer: B.
2. Which contract term most supports AI operational risk control?
   A) Unlimited seats
   B) Model-change and incident notification with audit rights
   C) Annual price freeze
   D) Vendor logo use
   Answer: B.
