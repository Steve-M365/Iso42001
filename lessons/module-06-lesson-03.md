# Module 6, Lesson 3 — CPS 234 and OWASP LLM Controls

## Learning outcome
Apply CPS 234 information security expectations and OWASP LLM Top 10
threats to design practical controls for AI agents and assistants.

## Script
CPS 234 asks a simple question: how do you protect information assets,
including those managed by third parties? AI expands that asset list.
Prompts can contain member data. Embeddings can leak meaning. Agent
credentials can act with real system access. Outputs can be wrong in ways
that create records you then rely on. Treat each as an information asset
with an owner, classification and controls. The OWASP LLM Top 10 gives
you the threat language. Prompt injection tries to hijack instructions.
Sensitive information disclosure leaks data through outputs. Excessive
agency gives an agent more permission than the task needs, which is why
human approval before writes matters. Supply chain and poisoning risks
arrive through models, plug-ins and retrieval sources. Unbounded
consumption turns cost and availability into security issues. Your
controls should be boring and layered: least-privilege tool scopes,
approved data sources, input and output filtering, retrieval source
integrity, rate and cost limits, logging of prompts and tool calls, and
red-team or evaluation gates before release. Assess vendor security
capability before you connect member data, test controls including third
parties, and know the CPS 234 notification expectations for material
incidents and control weaknesses. Security is not a phase after build.
For agents, security is the design. Test those controls with realistic attack prompts before members or attackers test them for you in production.

## Key points
- Prompts, embeddings, agent credentials and outputs are information assets
- Design against prompt injection, disclosure and excessive agency
- Least privilege, filtering, logging and eval gates before release

## Artefact
AIMS improvement and APRA mapping template
(templates/aims-improvement-apra-map.md) — CPS 234 / OWASP control map.

## Quiz (original)
1. An agent can read member records and send emails without approval.
   The primary OWASP concern is:
   A) Excessive agency
   B) Unbounded consumption only
   C) Misinformation only
   D) Vector weakness only
   Answer: A.
2. Under CPS 234, prompts containing member data should be treated as:
   A) Disposable chat history
   B) Information assets needing owner, classification and controls
   C) Vendor property
   D) Out of scope if encrypted in transit
   Answer: B.
