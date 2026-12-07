# Security guide and incident log

**Project:** NASA C-MAPSS FD001 predictive maintenance — Group 07  
**Owner:** Romilson  
**Review:** Each milestone  
**Status:** Phase 3 documentation draft; team review required. Candidate v0.1.0 remains release withheld.

## 3.2 Assets and trust boundaries

| Asset | Why it matters | Who may change it | Trust boundary |
| --- | --- | --- | --- |
| FD001 data files (raw) | All results depend on them. A Kaggle copy was used. | Nobody (read-only, not committed) | External source to team storage |
| Preparation and training code | Defines features, cap and split, so it defines the result. | Team, through reviewed pull request | Developer machine to repository |
| Model artifact (rul_model_v0.1.0.joblib) | The component that produces every estimate. Loading a joblib file runs code, so a swapped file is a code-execution risk. | ML developer, then registry | Repository or storage to scoring script |
| Scoring script and input guard | Last line of defence against bad inputs. | Team, through reviewed pull request | User input to model |
| Governance files (acceptance_criteria.json, policy_checklist.json, release note) | The release gate reads them. Editing them changes the gate result. | Owner, with independent review (new rule) | Repository to release decision |
| Review record | Evidence of human decisions. Will hold reviewer identifiers. | Append-only by the scoring workflow | Reviewer to log |
| Repository, Jira board, shared storage | Hold everything above plus team identities. | Team members only | Third-party platforms |

## 3.3 Findings and measures

The rating columns use High, Medium and Low in the context of an academic prototype with no network exposure. The residual rating is what we expect once the listed measure is implemented. Where the status is Backlog, the residual rating is a target and not an achieved result.

| ID | Finding | Inherent | Measure | Status | Residual |
| --- | --- | --- | --- | --- | --- |
| V1 | Model file can be swapped or tampered with. Loading an untrusted joblib file can execute arbitrary code. | High | SHA-256 manifest for each model, checked before loading. Load only from the models folder. Consider exporting to a data-only format (for example ONNX) for any deployment. | Backlog (code in Appendix C) | Low |
| V2 | Training data provenance. The files are a Kaggle copy. Counts match the published description but no checksum is recorded. | Medium | Record file hashes and row counts in a dataset card. Compare with a copy from the NASA repository when it is accessible. | Partly done (P2 counts). Hashes: Defined (P3) | Low |
| V3 | Subtly manipulated or faulty inputs. The guard accepts values up to the training range plus 25%, so in-range manipulation or a drifting sensor passes. | Medium | Add plausibility checks across cycles (rate-of-change limits, flat-line detection). Run a perturbation test and report how much the estimate moves. Log guard decisions. | Guard: Done (P2). Extra checks: Backlog | Medium |
| V4 | Secrets in repository, notebooks or board. .gitignore exists, but nothing detects an accidental commit. | Medium | Turn on secret scanning or a pre-commit scanner. Use multi-factor sign-in on GitHub and Jira. Rotate any exposed key. | Partly done (P2). Scanning: Backlog | Low |
| V5 | Dependency risk and version drift. Saved scikit-learn models are tied to the library version. Libraries can contain known vulnerabilities. | Medium | Pin versions in requirements.txt. Record Python and library versions in the model card. Run a dependency audit at each milestone and apply critical fixes within 7 days. | Defined (P3) | Low |
| V6 | Governance files can be edited to pass the gate. | High | Protect the files with required review by someone other than the author. Tag the frozen criteria and make the gate record the commit it read. Enable branch protection on main. | PR review: Done (P2). Protection and tag: Backlog | Low |
| V7 | Review log introduces personal data and can be altered. | Medium | Pseudonymous reviewer ID, coded decision and reason fields, append-only file, access limited by role, retention limit (Section 3.4). | Defined (P3). Code in Appendix C | Low |
| V8 | Repository or board visible to outsiders. The Phase 2 report contains board screenshots and a repository path. | Low | Confirm that the repository and the board are private and limited to team and supervisor. Review screenshots before sharing. | Backlog (team to confirm) | Low |
| V9 | Model extraction through repeated queries. Not possible today because there is no public endpoint. | Low | Keep the prototype offline. For any future service: authentication, rate limits and outputs limited to the RUL, version and status. | Defined (P3) | Low |
| V10 | No backup of the model, data copy and records. A lost laptop or deleted branch loses the evidence. | Low | Keep the repository as the system of record with a second copy of models and reports in approved shared storage. | Defined (P3) | Low |

One important point sits behind V3. The input guard in Phase 2 is effective against broken data (missing columns, short history, out-of-range values) but it is not designed to detect a deliberate or gradual manipulation that stays inside the allowed range. We therefore do not claim robustness against adversarial input. The perturbation test and the plausibility checks reduce the exposure, and human review remains the final control.

## 3.4 Privacy review

The Phase 1 position was that the prototype would not process personal information. That remains true for the data and the model. It is no longer fully true for the project as a whole, because the human review workflow, the repository and the board all hold identifiers of people.

| Data held | Personal data? | Purpose | Treatment |
| --- | --- | --- | --- |
| FD001 sensor and setting data | No. Public, simulated, no individuals. | Training and evaluation | No privacy controls needed beyond citing the source. |
| Model artifacts and reports | No. | Prediction and evidence | Integrity controls only. |
| Review log (reviewer ID, decision, timestamp) | Potentially yes. A pseudonymous ID is still personal data if it can be linked back to a person. | Audit trail of human decisions | Pseudonymous ID such as R-03, with the mapping held separately by the security steward. Coded reasons instead of free text. Access limited to team and supervisor. |
| Repository history and commit emails | Yes. Names and emails of team members. | Version control | Use institutional or project email addresses. Team members are informed that history is retained. |
| Jira board and screenshots | Yes. Names of team members. | Project management | Keep the board private. Include only what the report needs. |

Privacy by design measures. Collect only the fields the review needs. Use coded reason fields so that free text cannot carry personal information. Set a retention rule: keep the review log and the repository until the course requirements for the project end, then archive or delete them according to a recorded decision by the data steward and the owner. If real operator or company data were ever considered, a privacy impact assessment and written authorization would be required before any use, as already stated in Phase 1.

## 3.6 Security test plan

Phase 2 tested input rejection (7 of 7 tests passed) and human review output fields. The security review adds the following tests, which should be added to the tests folder and run with the rest of the suite:

| Test | Expected result | Covers |
| --- | --- | --- |
| Replace the model file with a modified copy, then run predict.py | Scoring stops with an integrity error. No prediction is produced. | V1 |
| Edit acceptance_criteria.json in a branch without independent review | Merge is blocked, or the gate reports a mismatch with the frozen tag. | V6 |
| Commit a dummy token to a test branch | Secret scanner flags it before merge. | V4 |
| Perturb each input sensor by a fixed fraction of its standard deviation and measure the change in RUL | Sensitivity table produced and reviewed. Large sensitivities are documented as limitations. | V3 |
| Feed a series with a flat-lined sensor or a sudden jump inside the allowed range | Plausibility check flags the engine for review. | V3 |
| Write a review record with a free-text field or an unknown reviewer format | Record is rejected. | V7 |
| Run the dependency audit tool on requirements.txt | No unresolved critical findings, or a documented exception. | V5 |

## 3.7 Incident response procedure

Phase 1 had a short rule: notify the team, restrict access, replace credentials and document. The final procedure adds severity levels and a closing review.

| Level | Example | Target response (student team) | Required actions |
| --- | --- | --- | --- |
| S1 Critical | Altered model file, exposed credential, gate files changed without review. | Same working day | Freeze scoring and releases. Restrict access. Roll back to the last approved version. Rotate credentials. Notify the supervisor. |
| S2 High | Action-level monitoring threshold crossed, or critical dependency vulnerability. | Within 2 working days | Open a change request. Investigate cause. Decide on retraining or rollback. |
| S3 Medium | Warning-level threshold, minor policy deviation. | By the next milestone | Log, assign owner, review in the weekly meeting. |
| S4 Low | Documentation gap or cosmetic defect. | Backlog | Track on the board. |

Every incident gets a log entry with date, level, cause, action and the person who closed it. After S1 and S2 incidents the team holds a short review and records what changed in policy, code or documentation. These targets are for a student project. A real deployment would set response times from operational risk.

## 3.8.4 Security Control Implementation Evidence

To strengthen the security posture of the AI based predictive maintenance system, the project team established a structured verification process for the security controls identified during Phase 3.

Each control must be supported by reproducible technical evidence, including automated test results, repository configuration records, dependency audit reports, artifact integrity verification, and independent review decisions.

The verification process distinguishes between implemented controls, controls awaiting verification, and controls that remain in the implementation backlog. A security control shall only be classified as implemented and verified when its associated acceptance criteria have been satisfied and the supporting evidence has been reviewed.

Any unresolved security findings shall remain documented in the project risk register. The model shall retain its academic prototype status, and release approval shall remain withheld until all mandatory security and governance requirements have been satisfied.

| Control ID | Implementation Status | Verification Evidence | Current Status |
| --- | --- | --- | --- |
| V1 | Model artifact integrity | SHA-256 verification and tampering test | Pending |
| V2 | Dataset integrity | Dataset checksum manifest | Pending |
| V3 | Input plausibility | Sensor perturbation and flat-line tests | Partially implemented |
| V4 | Secret scanning | Secret scanning report | Pending |
| V5 | Dependency security | Pinned requirements and audit report | Pending |
| V6 | Governance file protection | Branch protection and independent review | Partially implemented |
| V7 | Human review privacy | Validated pseudonymous review records | Pending |
| V8 | Repository access | Repository visibility and access review | Pending verification |
| V9 | Model extraction prevention | Confirmation of offline operation | Defined |
| V10 | Backup and recovery | Backup and restoration test | Defined |

Source: Group 07 – Phase 3 Security and Privacy Review.

## 3.8.7 Residual Security Risks and Limitations

Although the security enhancements strengthen the integrity and reliability of the predictive maintenance prototype, certain residual risks remain.

Cryptographic integrity verification depends on the protection and authenticity of the reference manifests. SHA-256 verification alone does not prevent unauthorized model extraction, guarantee model authenticity, or eliminate all risks associated with serialized model loading.

Input validation reduces exposure to malformed data but does not guarantee protection against sophisticated adversarial manipulation.

Dependency vulnerability scanning identifies known vulnerabilities but cannot guarantee the absence of undiscovered security weaknesses.

The prototype remains an academic system trained on simulated NASA C-MAPSS data and has not been certified or validated for operational aviation maintenance environments.

All unresolved security risks must remain documented in the risk register and be considered during future maintenance, independent review, and release approval activities.

## Evidence reconciliation
Figures 3–8 report implementation activities for integrity, scanning and tests. The status table in 3.8.4 predates some of these activities; retain pending verification until code, raw logs and independent review are available. A hash is not proof of authenticity unless its reference is trusted. Keep the prototype offline.

## Incident log template
| ID | Date | Severity | Cause | Containment | Owner | Evidence | Closure date |
| --- | --- | --- | --- | --- | --- | --- | --- |
| TBD | TBD | TBD | TBD | TBD | TBD | TBD | Open |
