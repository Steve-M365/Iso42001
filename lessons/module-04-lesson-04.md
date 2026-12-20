# Module 4, Lesson 4 — Bias and Fairness Testing

## Learning outcome
Test AI outcomes for unfair bias across relevant groups, set thresholds,
and remediate through data, design and human controls.

## Script
Fairness is not a vibe; it is a test result. This final lesson in Module 4
covers bias and fairness testing. Bias enters through training data that
reflects past decisions, proxies for protected attributes, design choices
about who the system works well for, and feedback loops that amplify early
patterns. Postcode, name, language and channel can all act as proxies.
Start by defining, for each use case, which groups could be disadvantaged
and what unfair outcome would look like: lower approval rates, worse
service, more friction, poorer explanations. You cannot test what you have
not defined. Then measure. Compare outcomes, error rates and service
quality across relevant cohorts using lawfully held data, with privacy and
legal input on what you may collect for testing. Set thresholds in advance
that trigger investigation, and keep the test set and results as evidence.
Remediation follows the cause: fix data, remove or constrain proxy
features, adjust thresholds, add human review for affected cohorts, or do
not deploy. Retest after every material model, data or prompt change,
because fairness drifts with the system. Report results to governance in
plain language, including what you could not measure. In a super fund,
fair treatment of members is a trustee obligation, not a brand value.
Next module: proving the system works, through monitoring and audit. Where measurement is impossible, say so explicitly and strengthen human review instead of claiming assurance you do not have.

## Key points
- Define disadvantaged groups and unfair outcomes before testing
- Measure outcome/error/service gaps; thresholds set in advance
- Remediate cause (data, proxies, thresholds, review); retest on change

## Artefact
Fairness testing plan and results log (templates/human-oversight-canvas.md,
fairness section).

## Quiz (original)
1. Postcode strongly predicts an AI triage outcome. Concern: A) None
   B) It may proxy protected attributes and drive unfair outcomes
   C) It is always illegal to use D) It improves fairness. Answer: B.
2. Fairness testing should be repeated: A) Once at launch
   B) After material model, data or prompt changes C) Never
   D) Only after complaints. Answer: B.
