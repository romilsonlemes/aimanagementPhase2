# Policy register and acceptance criteria

**Project:** NASA C-MAPSS FD001 predictive maintenance — Group 07  
**Owner:** Romilson  
**Review:** Each milestone  
**Status:** Phase 3 documentation draft; team review required. Candidate v0.1.0 remains release withheld.

## 5.2 Final policy register

| ID | Policy (final wording) | What changed from Phase 1, and why | Owner | Review |
| --- | --- | --- | --- | --- |
| P-01 AI governance | A project owner and a model owner are named. Every gated artifact has an author, an independent reviewer and an approver, who are three different people where the team size allows it, and never the author alone. Decisions are recorded in a decision log. | Phase 1 allowed role combinations. Phase 2 showed one person holding too many. Separation of duties is now explicit (Section 6). | Project owner | Each milestone |
| P-02 Data governance | Record source, version, checksum and row counts of every dataset. Keep raw data read-only and uncommitted. Document every derived dataset, removed sensor, cap and seed. Declare when official test labels have been used. | Added checksums (V2) and the test-label declaration rule (Section 4.6). | ML developer, data steward | Each data change |
| P-03 Model quality | Compare every candidate with a baseline and with the approved model. Report MAE, RMSE, signed error, overestimation share and size, worst engines and alert recall. Select with engine-grouped validation only. Update the model card. | Added overestimation and alert recall as criteria and the rule against test-set selection. | ML developer, QA | Each release |
| P-04 Human oversight | RUL estimates are advisory. Every output carries the advisory notice, model version and review status. A reviewer records a coded decision. Reviewer guidance explains known weaknesses (late-life accuracy, overestimation, missed alerts). | The decision record was missing in Phase 2. Added the coded record and reviewer guidance to reduce overreliance. | QA and human review lead | Each milestone |
| P-05 Ethical and responsible use | Never present results on simulated data as evidence of real-world reliability. Communicate uncertainty and limitations in every output and report. Do not use the model for any real maintenance or safety decision. | Unchanged in substance. Added a rule to remove or label outputs if the project is archived. | Project owner | Each release |
| P-06 Security | Least-privilege access. Multi-factor sign-in on repository and board. Secret scanning. Branch protection on main. Pinned dependencies with an audit at each milestone. Model artifacts verified by hash before loading. Governance files need independent review. Incident procedure with severity levels. | Expanded from general rules to the controls of Section 3.3, driven by findings V1 to V10. | Security steward | Each milestone |
| P-07 Privacy | Use public non-personal data. Do not add employee or personal data. Reviewer identifiers are pseudonymous, reasons are coded, retention is limited. Any real data requires authorization and a privacy impact assessment first. | Phase 1 said no personal data. The review log, repository and board hold people's identifiers, so rules for them were added. | Security and privacy steward | Each milestone |
| P-08 Documentation | Keep versioned records of requirements, data, code, tests, models, risks, policies and decisions, indexed in one place with owner and review cycle. Correct documents when an error is found and say so in the change log. | Added the index and review cycles. Phase 2 found errors in Phase 1 documents. | Documentation lead | Each milestone |
| P-09 Compliance review | Before any real deployment, identify applicable privacy, safety, sector and cybersecurity requirements with qualified reviewers. Do not claim compliance or certification without it. | Unchanged. Section 3.5 now lists what the assessment would cover. | Project owner | Before any deployment |
| P-10 Lifecycle and change management (new) | Classify every change as Patch, Minor or Major. Use release gate v2. Never overwrite an approved version. Test rollback before each release. | New. Phase 1 had a seven-step list but no classes and no gate content. | Project owner, ML developer | Each release |
| P-11 Monitoring and incident response (new) | Operate the indicators in Section 4.2, record threshold crossings as tickets, and apply the severity levels in Section 3.7. | New. Monitoring was planned but not governed. | QA lead | Each evaluation cycle |
| P-12 Third-party and dependency management (new) | Record the origin of data and software. Prefer the original source. Review licences and vulnerabilities of dependencies. | New. Prompted by the Kaggle copy and the wrong references. | Data steward | Each milestone |
| P-13 Reproducibility and evidence integrity (new) | Fix seeds, versions and settings. Freeze acceptance criteria with a tag before evaluation. Use the official test labels only to report a final candidate, and declare any re-use. | New. Prompted by the limitation stated in Phase 2 Section 7.2. | ML developer, QA | Each evaluation |

## 5.4 Acceptance criteria, version 1.1

The Phase 2 criteria are kept, and new criteria are added to test overestimation, worst-case error and alert performance. The values below are proposed. They must be confirmed by the team, reviewed independently and frozen with a Git tag before any further evaluation. The model chosen in Phase 2 (v0.1.0) is judged under C1, C2, C7 and C8, because C3 to C6 compare a candidate with an already approved model, and none exists yet. Once v0.1.0 is approved, its measured values become the reference for C3 to C6.

| ID | Criterion | Reference or limit | Why |
| --- | --- | --- | --- |
| C1 | Validation RMSE is at most 50% of the constant-baseline RMSE. | Phase 2: 16.3 against a limit of 20.9 (50% of 41.7) | Kept from Phase 2. |
| C2 | Test RMSE is at most 50% of the constant-baseline RMSE. | Phase 2: 18.6 against a limit of 21.6 (50% of 43.1) | Kept from Phase 2. |
| C3 | A candidate's grouped cross-validation RMSE is no more than 5% above the approved model's. | If the approved value is 18.4, the limit is 19.3 | Prevents an update that makes accuracy worse. |
| C4 | A candidate's overestimation share is no more than 3 percentage points above the approved model's, and its mean overestimate is not larger. | Phase 2 reference on test: 59% and 13.9 cycles | Overestimation is the main risk. |
| C5 | A candidate's largest overestimate is no more than 10% above the approved model's. | Phase 2 reference on test: 58.3 cycles | Protects against rare large errors. |
| C6 | A candidate's experimental alert recall is not lower than the approved model's. Counts and false alarms are reported. | Phase 2 reference: 17 of 25 (68%), 1 false alarm | Missed near-failure engines are costly. The sample is small, so counts are reported. |
| C7 | Per-engine analysis and a table of the worst five engines are reported. | Report present | Averages hide large errors. |
| C8 | Process checks pass: split verified, advisory notice, input and security tests, release note, model card, independent approval. | All pass | Kept and extended. |
| C9 | The criteria file is tagged before evaluation, and the release note records the commit. | Tag exists before results | Shows criteria predate evidence. |

## 5.5 Standards crosswalk

The NIST AI RMF organizes AI risk management into four functions. The table shows where each is addressed in the project and what gaps remain. The crosswalk shows alignment with a voluntary framework. It does not show certification or legal compliance.

| Function | What the project did | Evidence | Remaining gap |
| --- | --- | --- | --- |
| Govern | Policies P-01 to P-13, roles, separation of duties, release gate, incident procedure. | Sections 5 and 6, policy checklist, change log | Independent approval not yet recorded. Decision log to start. |
| Map | Purpose, users, boundaries, data limits, risk register, threat map. | Phase 1 scope, Sections 3.1 to 3.3 | No stakeholder input beyond the team and the supervisor. |
| Measure | Baseline comparison, error metrics, per-engine analysis, alert test, grouped cross-validation, security tests, monitoring indicators. | Phase 2 Section 4.5, Sections 3.6 and 4.2 | Multi-cut-point evaluation, inference time and robustness tests still to be done. |
| Manage | Treatments for each risk, update protocol, rollback, calendar, incident levels. | Sections 3.3, 4 and 8.3 | Monitoring and security controls are in Backlog until built. |

## 5.6 Keeping policies current

Policies are reviewed at each milestone and after every S1 or S2 incident, every Major change and every release. A policy change is a documented change request: reason, the text before and after, reviewer and approver. The register carries a version number, and the policy checklist file read by the release gate is regenerated from it, so the gate always checks the current policies.

First release: comparative checks C3–C6 have no approved reference; document applicability and obtain independent safety-risk acceptance, not an automatic pass. C9 remains required.
