# Governance charter and RACI

**Project:** NASA C-MAPSS FD001 predictive maintenance — Group 07  
**Owner:** Romilson  
**Review:** Each milestone  
**Status:** Phase 3 documentation draft; team review required. Candidate v0.1.0 remains release withheld.

## 6.4 Decision-making process

The refined process is short enough for a three-person team and strict enough to prevent self-approval.

- Propose. The author opens a change request with reason, class (Patch, Minor, Major) and expected effect.

- Review. An independent reviewer checks code, tests, documents and evidence within 3 working days.

- Approve. The approver, a third person, decides after the gate result. Approval, reason and date go into the decision log.

- Escalate. If review or approval is not complete after the target, or if reviewers disagree, the supervisor is asked for guidance. Supervisor guidance is academic and does not replace operational or safety approval.

- Learn. Rejected changes and incidents are reviewed at the weekly meeting, and the policy is updated if needed.

## 6.5 Revised structure and RACI

R = responsible for doing the work, A = accountable and approves, C = consulted, I = informed. The last column names the independent reviewer, who is never the author. Where the owner is the author of a policy or criteria document, the QA lead approves it, so that no one approves his own work.

| Activity | Angel (ML) | Aaron (QA) | Romilson (Owner) | Supervisor | Independent reviewer |
| --- | --- | --- | --- | --- | --- |
| Scope and acceptance criteria | C | C | R | I | Aaron (approves) |
| Data checks and preparation | R | C | A | I | Aaron |
| Model training and evaluation | R | C | A | I | Aaron |
| Code review (pull requests) | R for ML code | R for QA code | R for documents | - | Another member, never the author |
| Monitoring operation | C | R | A | I | Angel |
| Security and privacy review | C | C | R | I | Aaron |
| Release approval | R (author) | C (reviewer) | A | I | Aaron |
| Incident response | R for model issues | R for process issues | A | I for S1 and S2 | Angel |
| Policy updates | C | A | R | I | Aaron (approves) |
| Documentation upkeep | R for technical docs | R for test and QA docs | A | I | Angel for owner documents |
| Risk register upkeep | C | R | A | I | Angel |

Notes. The maintenance subject-matter reviewer rotates among the members. If a member is absent, the supervisor is asked to name a temporary independent reviewer, and the release waits instead of going ahead without independent approval.

## 6.6 Governance indicators

| Indicator | Target | Evidence source |
| --- | --- | --- |
| Changes merged to main with independent review | 100% | Repository pull-request history |
| Time from review request to decision | Median at most 3 working days | Board and decision log |
| Gate failures caught before release | Count reported at each milestone | Gate output saved with release note |
| Risks past their review date | 0 | Risk register |
| Policies and documents past their review cycle | 0 at each release | Documentation index |
| Reviewer decisions recorded within target | At least 95% | Review log |
| Incidents closed within the severity target | 100% | Incident log |

No self-approval. Where the owner authors a change, assign another reviewer and approver; if independence cannot be achieved, withhold release.
