# Runbook and reviewer guide

**Project:** NASA C-MAPSS FD001 predictive maintenance — Group 07  
**Owner:** Aaron  
**Review:** Each release  
**Status:** Phase 3 documentation draft; team review required. Candidate v0.1.0 remains release withheld.

## Preconditions
Use an isolated Python environment and trusted repository checkout. Verify dataset and model manifests; do not deserialize an untrusted joblib file. Confirm the candidate version and dependencies.

## Local execution
From repository root, after installing the reviewed requirements:

```bash
python -m pytest tests/ -v
python src/predict.py
```

Check exit code and fresh output in `reports/prototype_output.csv`. A failed integrity check must stop scoring; do not reuse stale output. Commands are based on the project workflow and must be validated locally.

## Human review
Check input history, model version, advisory notice and known limitations. Record pseudonymous reviewer ID, coded decision/reason and timestamp. Never treat an estimate as a maintenance interval. Escalate abnormal inputs and uncertainty.

## 4.3 Handling issues promptly

A threshold crossing creates a ticket on the project board with the indicator, the value, the level and the batch or version affected. The severity levels and response targets in Section 3.7 apply. The first response is always the same sequence.

- Confirm the signal. Check for a data error, a changed file or a bug before suspecting drift.

- Contain. If an output could mislead, mark the affected outputs as under review. At S1, freeze scoring.

- Diagnose. Find out whether the cause is data, model, code, environment or people.

- Decide. Fix, retrain, roll back, or accept with a documented reason. Record the decision in the decision log.

- Verify and close. Run the tests, compare with the approved model and close the ticket with a note.

## 4.5 Update protocol and release gate v2

The Phase 1 protocol had seven steps. We keep them and add the lessons of Phase 2: the gate must test the real risks, it must read protected criteria, and it must verify the artifact it releases. The release gate in Phase 2 checked eight conditions. Version 2 checks the following, and any failure keeps the release withheld.

| # | Check | Source | New in v2? |
| --- | --- | --- | --- |
| 1 | Validation RMSE and test RMSE at most 50% of the constant baseline. | Phase 2 criterion | No |
| 2 | No engine shared between training and validation (automatic test). | Phase 2 | No |
| 3 | Invalid-input tests pass (7 of 7 in Phase 2) plus the new security tests from Section 3.6. | Phase 2 and 3 | Extended |
| 4 | Advisory notice and review status present in every output. | Phase 2 | No |
| 5 | Release note and updated model card exist for the candidate version. | Phase 2 and 3 | Extended |
| 6 | Overestimation criteria met against the approved model (Section 5.4). | Phase 3 | Yes |
| 7 | SHA-256 manifest of the model artifact verifies. | Phase 3 | Yes |
| 8 | Acceptance criteria file matches the frozen tag, and its commit is recorded in the release note. | Phase 3 | Yes |
| 9 | Dependency audit and secret scan are clear, or exceptions are documented and approved. | Phase 3 | Yes |
| 10 | Monitoring baseline exists for the candidate: drift report on reference data runs without error. | Phase 3 | Yes |
| 11 | Rollback to the previous approved version has been tested. | Phase 3 | Yes |
| 12 | Independent approval is recorded by a person who is not the author of the candidate. | Phase 2, tightened | Extended |

## 4.7 Rollback and continuity

- The previous approved model, its manifest and its release note stay in the models folder and are never edited.

- Rollback means pointing the scoring script to the previous version after the manifest check. It is tested before every release (gate check 11).

- The repository is the system of record. Reports and models are copied to approved shared storage at each milestone.

- If the team changes, a handover note lists the owners of each indicator, the open tickets and the location of the documents.

If no approved version exists, suspend scoring rather than rolling back to an unapproved candidate. Record recovery test evidence before release.
