# Module 4, Lesson 1 — Accountability and Human-in-the-Loop Design

## Learning outcome
Design human oversight that is real — named accountability, approval points,
override authority and workload that allows genuine review.

## Script
Human in the loop is the most claimed and least examined control in AI.
This lesson makes it real. Start with accountability. A model cannot be
accountable; a named role is. For each AI system, record who owns the
outcome, who approves deployment, and who can stop it. If the answer is
the vendor, you have outsourced accountability you still legally hold.
Next, design the loop. Put human approval before consequential or
irreversible actions: sending member communications, changing records,
moving money, closing cases. Low-risk, reversible steps can run
automatically with sampling and review. The approver needs the information
to judge: the source data, the model's reasoning or citations, confidence
signals, and a genuine reject path that does not punish them for using it.
Then protect the loop from itself. Automation bias makes people rubber
stamp. Counter it with workload limits, rotation, random deep reviews,
override-rate monitoring and training with deliberately wrong examples.
An override rate near zero is not proof of quality; it may prove nobody is
looking. Record approvals, edits and overrides as evidence, and review
them like any other control. In a super fund, the test is simple: could
you explain to a member, an auditor or APRA who decided, on what basis,
and how they could have said no? Next lesson: telling people AI is involved. That accountability chain should be visible on one page, with names, deputies and escalation times that work after hours too.

## Key points
- Named accountable owner; vendor never holds your accountability
- Approval before consequential/irreversible actions; real reject path
- Fight automation bias: workload, rotation, override-rate monitoring

## Artefact
Human oversight design canvas (templates/human-oversight-canvas.md).

## Quiz (original)
1. Override rates fall to near zero after go-live. Best interpretation:
   A) Perfect model B) Possible rubber-stamping; investigate review quality
   C) Remove oversight D) Increase automation. Answer: B.
2. Human approval is most important before: A) Reading a document
   B) Irreversible member-impacting actions C) Drafting internal notes
   D) Formatting text. Answer: B.
