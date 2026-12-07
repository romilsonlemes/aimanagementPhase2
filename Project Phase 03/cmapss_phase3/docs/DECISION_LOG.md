# Decision log

**Project:** NASA C-MAPSS FD001 predictive maintenance — Group 07  
**Owner:** Aaron  
**Review:** Weekly  
**Status:** Phase 3 documentation draft; team review required. Candidate v0.1.0 remains release withheld.

## 8.2 Decisions taken in Phase 3

| # | Decision | Reason | Section |
| --- | --- | --- | --- |
| D1 | Classify changes as Patch, Minor or Major and use release gate v2. | Different changes need different scrutiny, and the gate must test real risks. | 4.4, 4.5 |
| D2 | Adopt acceptance criteria v1.1 and freeze them by tag before any evaluation. | Criteria must cover overestimation and predate evidence. | 5.4 |
| D3 | Do not select models on the official test set. Declare any re-use. | The test labels have been seen once. | 4.6 |
| D4 | Verify every model artifact by SHA-256 before loading. | Joblib loading can execute code. | 3.3 (V1) |
| D5 | Protect governance files and branch main with required independent review. | The gate reads those files. | 3.3 (V6) |
| D6 | Use pseudonymous reviewer IDs, coded reasons and a retention limit. | Human review adds personal data. | 3.4 |
| D7 | Separate author, reviewer and approver for every gated artifact. | One person held too many roles. | 6.5 |
| D8 | Set a review target of 3 working days and escalation to the supervisor. | Phase 2 approval stayed open. | 6.4 |
| D9 | Operate the monitoring indicators with initial thresholds and recalibrate after the first cycles. | Monitoring was missing, and no reference exists for real data. | 4.2 |
| D10 | Treat the prototype as not releasable for operational use under any version. | Data are simulated. | 8.4 |

The above decisions are documented in the report; individual dates, approval identities and evidence have not been independently confirmed.

## New decision record template
| ID | Date | Change/commit | Author | Reviewer | Approver | Decision | Rationale | Evidence | Follow-up |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| TBD | TBD | TBD | TBD | TBD | TBD | Pending | TBD | TBD | TBD |

Candidate release: withheld pending independent approval. Record rejection as a valid outcome.
