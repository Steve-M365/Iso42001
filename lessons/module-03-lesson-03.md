# Module 3, Lesson 3 — AI Lifecycle Controls, Design to Decommission

## Learning outcome
Apply stage-gate controls across design, build, test, deploy, operate,
change and decommission for an AI system.

## Script
AI systems are not projects with a go-live date; they are services with a
lifecycle. This lesson walks the gates. At design, record the use case,
the decision the system influences, the risk tier, and whether AI is even
the right tool. A deterministic rule often beats a probabilistic model.
At build, control the data, prompts, tools and permissions. An agent should
have its own identity, least-privilege access, and human approval before
any write that matters. At test, evaluate before exposure: accuracy,
groundedness, refusal behaviour, bias checks, security testing and cost per
query, against a fixed test set you can rerun. Deployment is a change, not
an event: staged rollout, feature flags, a kill switch, and a fallback
process people have actually practised. In operation, monitor drift,
override rates, incidents, complaints and cost, with thresholds that
trigger review. Change is constant — new model versions, new data, new
prompts — so version everything and re-evaluate material changes before
release. Finally, decommission deliberately: revoke credentials, delete or
archive data and logs to schedule, remove integrations, and tell users what
replaces it. For exam answers, always name the gate, the evidence and the
owner. Next, the suppliers behind the system. Treat every gate as evidence for audit, not bureaucracy: if it is not recorded, it did not happen, however good the engineering was.

## Key points
- Stage gates: design, build, test, deploy, operate, change, decommission
- Agent identity, least privilege, human approval before consequential writes
- Version prompts/models/data; re-evaluate material change; kill switch tested

## Artefact
AI lifecycle stage-gate checklist (templates/ai-competence-matrix.md,
lifecycle section).

## Quiz (original)
1. A vendor silently upgrades the underlying model. Your control should:
   A) Accept it B) Detect version change, re-run evaluations, approve before
   continued use C) Turn off logging D) Rewrite the policy. Answer: B.
2. Decommissioning an agent must include: A) A farewell email only
   B) Credential revocation, data/log disposal and integration removal
   C) Keeping access just in case D) Deleting the risk register. Answer: B.
