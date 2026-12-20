# Module 3 Artefacts — Support & Operation

## AI competence and awareness matrix
| Role | Required competence | Evidence | Refresher due | Owner |
|---|---|---|---|---|
| AI system owner | Lifecycle, risk, vendor mgmt |  |  |  |
| Approver / human in loop | Domain, bias, escalation |  |  |  |
| Builder / configurator | Platform, security, evals |  |  |  |
| Risk reviewer | AIMS, CPS 230/234, privacy |  |  |  |
| All staff | Approved tools, data rules |  |  |  |

## AI data register and quality gate
| Dataset / corpus | Owner | Source & provenance | Classification | Refresh | Quality check | Consumers (model/agent) |
|---|---|---|---|---|---|---|

## AI lifecycle stage-gate checklist
- [ ] Design: use case, risk tier, AI-vs-rules decision recorded
- [ ] Build: agent identity, least privilege, approval before writes
- [ ] Test: eval set passed (accuracy, groundedness, bias, security, cost)
- [ ] Deploy: staged rollout, kill switch, fallback practised
- [ ] Operate: drift/override/incident/cost monitoring with thresholds
- [ ] Change: versioned model/prompt/data; material change re-evaluated
- [ ] Decommission: credentials revoked, data/logs disposed, users notified

## AI supplier and fourth-party register
| Vendor | Model provider | Hosting / region | Sub-processors | Critical operation? | CPS 230 MSP? | Change-notice terms | Exit / substitute |
|---|---|---|---|---|---|---|---|
