# Risk register

**Project:** NASA C-MAPSS FD001 predictive maintenance — Group 07  
**Owner:** Aaron  
**Review:** Each milestone  
**Status:** Phase 3 documentation draft; team review required. Candidate v0.1.0 remains release withheld.

## 8.3 Final risk register

Risks R1 to R7 come from Phase 1 and were updated in Phase 2. R8 to R12 are new. Status values reflect what is evidenced today. A control marked Backlog does not reduce the risk until it is built.

| ID | Risk | Phase 3 treatment | Status | Owner |
| --- | --- | --- | --- | --- |
| R1 | RUL overestimation (59% of test engines, up to 58.3 cycles). | Experiments E1 to E3, criteria C4 and C5, monitoring of share and size, reviewer guidance. | Open. No reduction is claimed yet. | Angel |
| R2 | RUL underestimation (mean 12.9 cycles). | Tracked with R1. Alert threshold study. | Open, monitored | Aaron |
| R3 | Synthetic-to-real gap. | Notice in every output. Robustness test on FD002 to FD004 helps but is still simulated. | Open, cannot be closed with this data | Romilson |
| R4 | Data or target leakage. | Automatic test, grouped selection, rule for test-label use (P-13). | Controlled | Angel |
| R5 | Unauthorized changes. | Pull-request review, branch protection, protected governance files, hash manifest. | Controlled for code. Others in Backlog | Romilson |
| R6 | Model drift. | Indicators and levels defined in Section 4.2. | Open. Build is Backlog | Aaron |
| R7 | Overreliance on AI. | Advisory notice, reviewer guide with known weaknesses, coded decision record. | Partly controlled | Aaron |
| R8 | Role concentration weakens independent review. | Separation of duties, RACI, review target. | Defined. To confirm in practice | Romilson |
| R9 | Model artifact tampering or unsafe loading. | Hash manifest, load from registry only, ONNX export evaluated. | Backlog | Angel |
| R10 | Test evidence re-used and no longer independent. | P-13, grouped selection, declaration. | Defined | Angel |
| R11 | Personal data in review log, repository and board. | Pseudonymous IDs, coded reasons, retention, private repository. | Defined. Backlog for code | Romilson |
| R12 | Software ageing and dependency vulnerabilities. | Pinned versions, audit each milestone, versions in model card. | Defined | Romilson |

## Review procedure
For each risk record review date, evidence, residual rating, next action and due date. Do not close a risk on the basis of a screenshot alone. Escalate overdue high risks to the owner and supervisor.
