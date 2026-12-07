# Monitoring plan

**Project:** NASA C-MAPSS FD001 predictive maintenance — Group 07  
**Owner:** Aaron  
**Review:** Each evaluation  
**Status:** Phase 3 documentation draft; team review required. Candidate v0.1.0 remains release withheld.

## 4.2 Monitoring protocol

Phase 1 listed five monitoring areas. The table turns them into indicators with a method, a reference value taken from Phase 2 where one exists, a warning level and an action level. The levels are initial values chosen by the team. They are not industry limits, and they should be recalibrated after the first monitoring cycles. Reference values that need labels (RUL, alert recall) can only be computed when real outcome values are available. In the academic setting this means the validation and test engines, or simulated drift experiments.

| Indicator | Method | Reference (Phase 2) | Warning | Action | Frequency | Owner |
| --- | --- | --- | --- | --- | --- | --- |
| Data completeness and duplicates | Count missing values, duplicate rows, cycle gaps per batch. | 0 missing, 0 duplicates, 0 gaps | Above 0.5% of rows | Above 2% of rows | Every batch | Aaron |
| Input rejection rate | Share of engines rejected by the input guard. | 0 of 100 test engines rejected | Above 5% of a batch | Above 15% of a batch | Every batch | Aaron |
| Feature drift | Population Stability Index (PSI) per sensor against the training data, with sensor-level reports. | Defined on training data | PSI above 0.10 on any sensor | PSI above 0.25 on any sensor, or above 0.10 on three or more | Every batch | Angel |
| Prediction drift | PSI of predicted RUL against predicted RUL on reference data. | Defined on test predictions | Above 0.10 | Above 0.25 | Every batch | Angel |
| Rolling RMSE | RMSE of estimates against reference RUL when available. | 18.6 cycles (test) | Above 23.3 (+25%) | Above 27.9 (+50%) | Each evaluation cycle | Angel |
| Overestimation share and size | Share of engines with positive signed error, mean and largest overestimate. | 59%, mean 13.9, largest 58.3 cycles | Share above 65% or largest above 70 cycles | Share above 70% or largest above 80 cycles | Each evaluation cycle | Aaron |
| Experimental alert recall | Recall of the 30-cycle alert test on engines with 30 or fewer cycles left. | 68% (17 of 25) | Below 60% | Below 50% | Each evaluation cycle | Aaron |
| Reviewer workflow | Share of outputs with a recorded decision within 3 working days. Share of outputs rejected by reviewers. | No baseline yet | Decision rate below 95% | Decision rate below 80% | Weekly | Aaron |
| Scoring time | Time to score one engine and one batch. | Not measured in Phase 2 | More than 2 times baseline | More than 5 times baseline | Each release | Angel |
| Security signals | Hash mismatch, unreviewed merge to main, critical dependency alert, access list changes. | None recorded | Any non-critical alert | Any hash mismatch, unreviewed merge to main or critical alert | Each milestone, and on alert | Romilson |
| Documentation freshness | Documents older than their review cycle. | See Section 7.1 | One document overdue | Any policy or model card overdue at release | Each milestone | Romilson |

Two cautions apply to this table. First, the alert recall rests on only 25 engines, so a change of a few engines moves it by many points. Monitoring will report the count and a confidence interval alongside the percentage and will not trigger an action level on fewer than 25 eligible engines. Second, PSI levels of 0.10 and 0.25 are common rules of thumb, not standards, and PSI depends on the number of bins and on sample size. The team should confirm the levels with a simulated drift test before relying on them.

## 4.3 Handling issues promptly

A threshold crossing creates a ticket on the project board with the indicator, the value, the level and the batch or version affected. The severity levels and response targets in Section 3.7 apply. The first response is always the same sequence.

- Confirm the signal. Check for a data error, a changed file or a bug before suspecting drift.

- Contain. If an output could mislead, mark the affected outputs as under review. At S1, freeze scoring.

- Diagnose. Find out whether the cause is data, model, code, environment or people.

- Decide. Fix, retrain, roll back, or accept with a documented reason. Record the decision in the decision log.

- Verify and close. Run the tests, compare with the approved model and close the ticket with a note.

## 4.11 Maintenance Calendar

| Cadence | Activities | Owner |
| --- | --- | --- |
| Every run or batch | Data checks, input guard, drift report, scoring-time log. | Aaron, Angel |
| Weekly (team meeting) | Review open tickets and thresholds crossed. Review reviewer-decision rate. Update board. | All members |
| Each milestone | Access review, dependency audit, secret scan, documentation freshness check, hash manifest check, risk register update. | Romilson, Aaron |
| Each evaluation cycle | Rolling performance indicators, alert recall, overestimation. Calibrate thresholds. | Angel, Aaron |
| Each release | Release gate v2, rollback test, release note, model card. | Angel (author), Aaron (reviewer), Romilson (approver) |
| Each semester or yearly in a real deployment | Policy review, governance review, standards crosswalk review, restore test of backups. | Romilson with supervisor |

## Monitoring record
Record batch ID, model version, data hash, indicator, sample size, observed value, threshold, action, owner and evidence. Label-dependent metrics are unavailable until reference RUL is available; do not substitute predictions as ground truth. Thresholds are proposed, not industrial limits.
