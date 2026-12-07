
# AI-Based Predictive Maintenance
## NASA C-MAPSS FD001 — Phase 3: Reflection and Finalization

![Python](https://img.shields.io/badge/Python-3.12-blue)
![Machine Learning](https://img.shields.io/badge/ML-Random%20Forest-green)
![Dataset](https://img.shields.io/badge/Dataset-NASA%20C--MAPSS-orange)
![Model](https://img.shields.io/badge/Model-v0.1.0-blue)
![Project](https://img.shields.io/badge/Project-Phase%203-purple)
![Release](https://img.shields.io/badge/Release-Withheld-red)
![Purpose](https://img.shields.io/badge/Purpose-Academic-lightgrey)

---

## 1. Project Overview

This project was developed as part of the Integrated Artificial
Intelligence program at the Southern Alberta Institute of Technology
(SAIT).

The objective is to design, develop, evaluate, and responsibly manage
an AI-based predictive maintenance prototype capable of estimating
the Remaining Useful Life (RUL) of simulated turbofan engines using
the NASA C-MAPSS FD001 dataset.

The project combines machine learning with security, privacy,
responsible AI governance, risk management, documentation, and
long-term system maintenance.

The system is intended exclusively for academic and experimental
purposes. It is not certified or validated for industrial deployment,
aircraft maintenance, airworthiness assessment, or autonomous
safety-critical decision-making.

---

## 2. Project Team

**Institution:** Southern Alberta Institute of Technology (SAIT)

**Program:** Integrated Artificial Intelligence

**Group:** Group 07

| Team Member | Governance Role |
|---|---|
| Romilson Lemes Cordeiro | Project Owner / Approver |
| Angel Daniel Bustamante Perez | Author / ML Developer |
| Aaron Fung | Independent Reviewer |

---

## 3. Project Phases

### Phase 1 — Design and Planning

Phase 1 established the initial project foundation, including:

- Problem definition and project objectives.
- Dataset selection and system boundaries.
- Machine learning evaluation methodology.
- Initial security and privacy considerations.
- Risk identification and mitigation planning.
- Responsible AI policies and standards.
- Governance roles and responsibilities.
- Maintenance and update planning.

### Phase 2 — Development and Implementation

Phase 2 transformed the original design into a functional
machine learning prototype.

The main activities included:

- Data preparation and feature engineering.
- Machine learning model development.
- Comparative model evaluation.
- Engine-separated training and validation.
- Data leakage prevention.
- Input validation.
- Remaining Useful Life prediction.
- Human review requirements.
- Automated testing.
- Initial release gate implementation.
- Experimental performance analysis.

### Phase 3 — Reflection and Finalization

Phase 3 focuses on responsible AI system finalization.

The main activities include:

- Comprehensive project reflection.
- Security and privacy assessment.
- Model artifact integrity verification.
- Dataset integrity verification.
- Repository secret scanning.
- Dependency vulnerability assessment.
- Dependency version pinning.
- Maintenance and monitoring strategy.
- Finalization of policies and acceptance criteria.
- Governance structure evaluation.
- Documentation consolidation.
- Release readiness assessment.
- Identification of remaining implementation activities.

Phase 3 retains the predictive performance results established
during Phase 2. No new model performance claims are introduced.

---

## 4. System Architecture

The prototype follows a modular architecture that separates
data processing, model development, prediction, security,
governance, and documentation.

```mermaid
flowchart TD
    A[NASA C-MAPSS FD001 Dataset] --> B[Data Preparation]
    B --> C[Feature Engineering]
    C --> D[Model Training and Evaluation]
    D --> E[Random Forest Model v0.1.0]
    E --> F[Model Integrity Verification]
    F --> G[Input Validation]
    G --> H[RUL Prediction]
    H --> I[Advisory Output]
    I --> J[Human Review Required]

    D --> K[Experimental Results]
    K --> L[Release Gate]
    M[Acceptance Criteria] --> L
    N[Governance Checklist] --> L

    L --> O{Release Decision}
    O -->|All requirements satisfied| P[Release Approval]
    O -->|Requirements not satisfied| Q[Release Withheld]
```

The prediction workflow must verify the integrity of the model
artifact before loading it.

The proposed Phase 3 lifecycle extends the existing architecture
with monitoring, enhanced release verification, and documented
human review records.

---

## 5. Project Structure

```text
cmapss_phase3/
|
|-- data/
|   `-- raw/
|       |-- train_FD001.txt
|       |-- test_FD001.txt
|       `-- RUL_FD001.txt
|
|-- models/
|   |-- rul_model_v0.1.0.joblib
|   `-- MANIFEST.json
|       (required trusted manifest)
|
|-- security/
|   `-- artifact_integrity.py
|
|-- src/
|   |-- data_utils.py
|   |-- run_experiments.py
|   |-- predict.py
|   `-- release_gate.py
|
|-- tests/
|   |-- test_input_checks.py
|   `-- test_artifact_integrity.py
|
|-- reports/
|   |-- results.json
|   `-- security/
|       |-- dataset_checksums.sha256
|       |-- dependency_audit.json
|       `-- secret_scan.json
|
|-- docs/
|   |-- INDEX.md
|   |-- MODEL_CARD.md
|   |-- DATA_CARD.md
|   |-- POLICIES.md
|   |-- GOVERNANCE.md
|   |-- DECISION_LOG.md
|   |-- RISK_REGISTER.md
|   |-- SECURITY.md
|   |-- MONITORING_PLAN.md
|   `-- RUNBOOK.md
|
|-- acceptance_criteria.json
|-- policy_checklist.json
|-- requirements.txt
|-- requirements-lock.txt
|-- RELEASE_NOTES.md
`-- README.md
```

The model integrity manifest is required by the prediction
workflow but must be generated or restored from a trusted
reference if it is not included in the distribution.

Additional monitoring and human review modules are planned
extensions and are not represented as completed components
in this directory structure.

---

## 6. Dataset

The project uses the NASA Commercial Modular Aero-Propulsion
System Simulation (C-MAPSS) FD001 dataset.

The dataset contains simulated turbofan engine operating
conditions and sensor measurements.

### Required Dataset Files

| File | Description |
|---|---|
| train_FD001.txt | Run-to-failure training trajectories |
| test_FD001.txt | Partial engine trajectories for testing |
| RUL_FD001.txt | Official Remaining Useful Life targets |

Place the files inside:

```text
data/raw/
```

### Dataset Characteristics

| Characteristic | Description |
|---|---|
| Dataset | NASA C-MAPSS FD001 |
| Training engines | 100 |
| Test engines | 100 |
| Operating conditions | 1 |
| Fault modes | 1 |
| Operating settings | 3 |
| Available sensor measurements | 21 |
| Selected sensors | 14 |
| Target variable | Remaining Useful Life |
| Target unit | Operating cycles |
| Training RUL cap | 125 cycles |
| Personal information | None in the simulation dataset |

The dataset represents simulated equipment and does not
establish the effectiveness of the model on real engines.

### Dataset Reference

NASA Prognostics Center of Excellence Data Repository:

https://www.nasa.gov/content/prognostics-center-of-excellence-data-set-repository/

---

## 7. Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.12 | Main programming language |
| NumPy | Numerical computation |
| Pandas | Data processing |
| Scikit-learn | Machine learning |
| Matplotlib | Data visualization |
| Joblib | Model serialization |
| Pytest | Automated testing |
| Hashlib | SHA-256 integrity verification |
| HMAC | Digest comparison |
| JSON | Configuration and evidence storage |
| Git | Version control |
| GitHub | Repository collaboration |
| Jira | Project and task management |
| Gitleaks | Repository secret scanning |
| pip-audit | Dependency vulnerability assessment |

---

## 8. Environment Setup

### 8.1 Prerequisites

Before running the project, ensure that the following
requirements are available:

- Python 3.12.
- Python pip package manager.
- Required NASA C-MAPSS FD001 dataset files.
- Trusted model artifact and integrity manifest.
- Git, if repository version control is required.

All commands should be executed from the project root.

```bash
cd cmapss_phase3
```

### 8.2 Create a Virtual Environment

```bash
python3.12 -m venv .venv312
```

### 8.3 Activate the Virtual Environment

#### macOS and Linux

```bash
source .venv312/bin/activate
```

#### Windows PowerShell

```powershell
.\.venv312\Scripts\Activate.ps1
```

### 8.4 Upgrade pip

```bash
python -m pip install --upgrade pip
```

### 8.5 Install Project Dependencies

The preferred installation method uses the pinned
dependency configuration:

```bash
python -m pip install -r requirements-lock.txt
```

Alternatively, the minimum project dependencies can
be installed using:

```bash
python -m pip install -r requirements.txt
```

The pinned dependency configuration is recommended
for reproducibility and compatibility with the
serialized machine learning model.

### 8.6 Verify the Environment

```bash
python --version
python -m pip check
```

The Python and scikit-learn versions should be compatible
with those used to create the model artifact.

---

## 9. Security Verification

Security is an essential component of the Phase 3
finalization process.

The project uses a combination of technical controls,
documented policies, governance procedures, and
verification evidence.

### 9.1 Dataset Integrity Verification

The SHA-256 reference checksums are stored in:

```text
reports/security/dataset_checksums.sha256
```

#### Linux

```bash
sha256sum -c reports/security/dataset_checksums.sha256
```

#### macOS

```bash
shasum -a 256 -c reports/security/dataset_checksums.sha256
```

Expected output when all files match the reference:

```text
data/raw/train_FD001.txt: OK
data/raw/test_FD001.txt: OK
data/raw/RUL_FD001.txt: OK
```

Checksum verification confirms that the local dataset
files match the recorded reference digests.

It does not independently establish the authenticity
of the original dataset source.

If any checksum fails, stop the workflow and investigate
the affected dataset file.

Do not regenerate the reference checksums merely to
suppress an integrity failure.

### 9.2 Model Artifact Integrity

The model integrity verification module is located at:

```text
security/artifact_integrity.py
```

The model artifact is located at:

```text
models/rul_model_v0.1.0.joblib
```

The required integrity manifest is:

```text
models/MANIFEST.json
```

The integrity control uses SHA-256 to verify the model
artifact before deserialization.

### 9.3 Generate the Trusted Model Manifest

Only generate a manifest after confirming that the
model artifact originates from a trusted and reviewed
project source.

If a trusted manifest already exists, verify it instead
of overwriting it.

From the project root, execute:

```bash
python - <<'PY'
from pathlib import Path
from security.artifact_integrity import create_manifest

model_path = Path("models/rul_model_v0.1.0.joblib")
manifest_path = Path("models/MANIFEST.json")

if not model_path.is_file():
    raise SystemExit("Model artifact not found.")

if manifest_path.exists():
    raise SystemExit(
        "Manifest already exists. Verify it instead."
    )

manifest = create_manifest(
    model_path,
    manifest_path
)

print("Model integrity manifest created.")
print(manifest)
PY
```

The generated manifest contains the model filename
and its SHA-256 digest.

Protect the trusted manifest against unauthorized
modification using repository access controls and
independent review.

Generating a manifest does not establish the authenticity
of an untrusted model artifact.

### 9.4 Verify the Model Artifact

```bash
python - <<'PY'
from security.artifact_integrity import verify_model

result = verify_model(
    "models/rul_model_v0.1.0.joblib",
    "models/MANIFEST.json"
)

print("Model integrity verified:", result)
PY
```

If verification fails, the model must not be loaded.

Joblib artifacts must only be deserialized when their
origin is trusted and integrity has been verified.

### 9.5 Fail-Closed Security Behavior

The prediction workflow is designed to stop execution
when required integrity information is unavailable
or when model verification fails.

The system must not generate new predictions from
an unverified model artifact.

### 9.6 Repository Secret Scanning

The existing secret scanning evidence is stored at:

```text
reports/security/secret_scan.json
```

Gitleaks can be used to repeat repository scanning.

For a Git repository, using a compatible Gitleaks version:

```bash
gitleaks git . \
    --report-format json \
    --report-path reports/security/secret_scan.json
```

For an extracted project directory without Git history:

```bash
gitleaks dir . \
    --report-format json \
    --report-path reports/security/secret_scan.json
```

Review the generated report before release approval.

Do not commit passwords, API keys, access tokens,
private keys, or other confidential information.

### 9.7 Dependency Vulnerability Assessment

The existing dependency audit evidence is stored at:

```text
reports/security/dependency_audit.json
```

To repeat the assessment:

```bash
python -m pip install pip-audit
```

```bash
pip-audit \
    -r requirements-lock.txt \
    --format json \
    --output reports/security/dependency_audit.json
```

Review all reported vulnerabilities and document
the corresponding mitigation or risk decision.

A vulnerability-free audit result applies only to
the dependencies and vulnerability information
available at the time of the assessment.

---

## 10. Machine Learning Model

### 10.1 Selected Model

| Property | Value |
|---|---|
| Algorithm | Random Forest Regressor |
| Model version | v0.1.0 |
| Dataset | NASA C-MAPSS FD001 |
| Prediction target | Remaining Useful Life |
| Prediction unit | Operating cycles |
| Training target cap | 125 cycles |
| Feature strategy | Current and rolling features |
| Release status | Candidate — release withheld |

The selected model was retained based on its validation
performance rather than selection using the official
test dataset.

### 10.2 Feature Engineering

The model uses:

- Selected sensor measurements.
- Three operating settings.
- Current-cycle measurements.
- Rolling sensor means.
- Rolling sensor variability.
- A five-cycle rolling window.

Engine identifiers and cycle numbers are not used
directly as model input features.

### 10.3 Model Training and Experimental Evaluation

The experiment workflow is implemented in:

```text
src/run_experiments.py
```

To reproduce the Phase 2 experiments:

```bash
python src/run_experiments.py
```

This operation may regenerate model artifacts and
experimental results.

Before running new experiments:

- Preserve the existing trusted model artifact.
- Preserve the original Phase 2 experimental evidence.
- Record the environment and dependency versions.
- Verify the dataset integrity.
- Review any changes to the experimental configuration.

A newly generated model artifact requires a new integrity
manifest and a new review decision.

Do not assume that an existing release approval applies
to a newly generated artifact.

---

## 11. Experimental Results

The following results were obtained during Phase 2
and retained as the reference for Phase 3.

| Metric | Constant Baseline | Random Forest | Reduction |
|---|---:|---:|---:|
| Validation RMSE | 41.7 | 16.3 | 60.9% |
| Test RMSE | 43.1 | 18.6 | 56.8% |
| Test MAE | 35.9 | 13.5 | 62.4% |

All error measurements are expressed in operating cycles.

The experimental results are available in:

```text
reports/results.json
```

### 11.1 Model Limitations

Despite the improvement over the constant baseline,
important limitations remain:

- The model overestimated RUL for 59% of test engines.
- The experimental alert missed 8 of 25 near-failure engines.
- The dataset represents simulated operating conditions.
- Real-world industrial performance has not been established.
- Predictive accuracy does not guarantee operational safety.

All predictions must remain advisory and subject
to human review.

---

## 12. Running Predictions

Before running predictions:

1. Activate the Python virtual environment.
2. Verify the required dependencies.
3. Verify the dataset integrity.
4. Confirm the model artifact originates from a trusted source.
5. Verify the model integrity manifest.

Execute:

```bash
python src/predict.py
```

The prediction workflow performs model integrity
verification and input validation before producing
advisory RUL estimates.

The prediction output includes information such as:

- Engine identifier.
- Estimated Remaining Useful Life.
- Model version.
- Advisory information.
- Human review status.

The initial human review status is:

```text
PENDING_HUMAN_REVIEW
```

This status indicates that the prediction has not
received a final human maintenance decision.

The prototype does not automatically authorize
maintenance actions or control equipment.

---

## 13. Automated Testing

Automated tests are located in:

```text
tests/
```

### 13.1 Run All Tests

```bash
python -m pytest tests/ -v
```

### 13.2 Run Tests in Compact Mode

```bash
python -m pytest tests/ -q
```

### 13.3 Run Input Validation Tests

```bash
python -m pytest tests/test_input_checks.py -v
```

### 13.4 Run Model Integrity Tests

```bash
python -m pytest tests/test_artifact_integrity.py -v
```

### 13.5 Save Test Evidence

```bash
mkdir -p reports/security
```

```bash
python -m pytest tests/ -v \
    > reports/security/test_results.txt 2>&1
```

Check the command exit status and review the report
before using it as release evidence.

### 13.6 Existing Test Coverage

The existing test suite addresses:

- Input validation.
- Required input columns.
- Invalid or missing values.
- Minimum engine history requirements.
- Sensor plausibility checks.
- Engine-separated evaluation.
- Human review output requirements.
- Valid model artifact integrity.
- Modified model artifact rejection.

### 13.7 Additional Recommended Tests

The Phase 3 improvement backlog includes:

- Missing model manifest rejection.
- Invalid manifest rejection.
- Missing model artifact rejection.
- End-to-end secure model loading.
- Dataset checksum failure.
- Duplicate or invalid cycle sequences.
- Human review record validation.
- Monitoring threshold verification.
- Release Gate v2 verification.
- Backup and recovery verification.

These tests must not be classified as completed until
they have been implemented and successfully executed.

---

## 14. Acceptance Criteria and Release Gate

The release process combines predictive performance
requirements with security, governance, documentation,
and independent approval requirements.

### 14.1 Acceptance Criteria

The executable acceptance criteria are stored in:

```text
acceptance_criteria.json
```

The existing implementation requires validation
and test RMSE to be no greater than 50% of the
corresponding constant baseline.

Phase 3 defines Acceptance Criteria v1.1, which
extends the original criteria to address:

- Predictive performance.
- Grouped cross-validation.
- Overestimation risk.
- Experimental alert performance.
- Per-engine error analysis.
- Security verification.
- Reproducibility.
- Controlled configuration changes.
- Independent review.

The executable configuration must be synchronized
with the finalized Phase 3 criteria before the
revised acceptance process can be considered operational.

### 14.2 Governance Checklist

The governance checklist is stored in:

```text
policy_checklist.json
```

Checklist values must reflect verified evidence
and actual governance decisions.

They must not be changed merely to obtain a
successful release gate result.

### 14.3 Execute the Release Gate

```bash
python src/release_gate.py
```

The existing release gate evaluates performance
and governance requirements.

Possible final results are:

```text
RELEASE APPROVED
```

or:

```text
RELEASE WITHHELD
```

A withheld release is a valid governance outcome
when one or more requirements remain unsatisfied.

### 14.4 Release Gate v2

Phase 3 defines an enhanced release gate that includes
additional security, monitoring, documentation, and
governance verification requirements.

The existing executable release gate must be updated
and tested against the finalized Phase 3 specification.

Until this work and the independent review are completed,
model v0.1.0 remains a release candidate.

---

## 15. Security and Privacy Management

The Phase 3 security assessment identified risks
associated with:

| Risk ID | Security or Privacy Area |
|---|---|
| V1 | Model artifact tampering |
| V2 | Dataset integrity |
| V3 | Invalid or manipulated inputs |
| V4 | Repository secret exposure |
| V5 | Vulnerable software dependencies |
| V6 | Unauthorized governance file changes |
| V7 | Human review record privacy |
| V8 | Repository access management |
| V9 | Unauthorized model extraction |
| V10 | Backup and recovery |

The corresponding controls and mitigation strategies
are documented in:

- [Security Documentation](docs/SECURITY.md)
- [Risk Register](docs/RISK_REGISTER.md)
- [Policies and Standards](docs/POLICIES.md)
- [Governance Framework](docs/GOVERNANCE.md)

The security and privacy framework is informed by
the NIST AI Risk Management Framework and relevant
security and privacy principles.

The project does not claim formal regulatory
certification or industrial security accreditation.

---

## 16. Maintenance and Monitoring Strategy

The maintenance strategy supports the long-term
reliability and sustainability of the AI system.

### 16.1 Monitoring Areas

The proposed monitoring framework addresses:

- Predictive performance.
- Rolling RMSE.
- Mean Absolute Error.
- Overestimation rate.
- Data completeness.
- Input rejection rate.
- Feature drift.
- Prediction drift.
- Inference performance.
- System reliability.
- Human review effectiveness.

### 16.2 Reference Monitoring Thresholds

| Monitoring Level | Rolling RMSE |
|---|---:|
| Phase 2 reference | 18.6 cycles |
| Warning threshold | 23.3 cycles |
| Action threshold | 27.9 cycles |

These are proposed academic monitoring thresholds.

They are not certified industrial safety thresholds.

RMSE monitoring requires actual outcome values
to become available for comparison with predictions.

### 16.3 Model Updates

Any model update should follow a controlled process:

1. Identify the reason for the proposed change.
2. Assess the associated risks.
3. Create a controlled development branch.
4. Implement and document the change.
5. Execute the applicable automated tests.
6. Evaluate predictive performance.
7. Repeat security verification.
8. Update model documentation and version information.
9. Execute the applicable release gate.
10. Obtain independent review and approval.
11. Preserve the previous trusted artifact.
12. Record the final release decision.

### 16.4 Rollback and Recovery

The maintenance strategy requires preservation of
trusted model artifacts, configuration files, and
supporting documentation.

Rollback must restore a compatible and verified
system version.

Where no previously approved release exists,
a failed candidate must remain withheld rather
than being represented as a successful rollback
to an approved production model.

### 16.5 Monitoring Implementation Status

The monitoring strategy is defined and documented.

Automated monitoring, drift reporting, and operational
rollback verification remain implementation or
validation activities where evidence is unavailable.

Additional information is available in:

- [Monitoring Plan](docs/MONITORING_PLAN.md)
- [Operational Runbook](docs/RUNBOOK.md)

---

## 17. Responsible AI and Governance

The project incorporates responsible AI principles
throughout the system lifecycle.

The governance framework emphasizes:

- Human oversight.
- Accountability.
- Transparency.
- Traceability.
- Reproducibility.
- Security and privacy.
- Independent review.
- Controlled model releases.
- Risk-informed decision-making.

### 17.1 Governance Roles

| Role | Responsibility |
|---|---|
| Author | Develops and documents proposed changes |
| Independent Reviewer | Evaluates evidence and compliance |
| Approver | Makes the final release decision |

The author should not independently approve
their own proposed release.

### 17.2 Human Review

Every prediction is advisory.

A qualified human reviewer must evaluate the
prediction before any maintenance decision
is considered.

The current prediction workflow provides the
PENDING_HUMAN_REVIEW status.

A persistent human review log, controlled decision
codes, pseudonymous reviewer identifiers, and
associated access controls are defined Phase 3
improvements requiring further integration.

### 17.3 Decision Records

Governance decisions should be recorded in:

```text
docs/DECISION_LOG.md
```

Each decision should identify:

- Decision date.
- Model version.
- Change or release under review.
- Supporting evidence.
- Responsible governance role.
- Decision outcome.
- Decision rationale.
- Remaining conditions or risks.

Additional information is available in:

- [Governance Framework](docs/GOVERNANCE.md)
- [Decision Log](docs/DECISION_LOG.md)
- [Policies and Standards](docs/POLICIES.md)

---

## 18. Documentation Catalogue

The Phase 3 documentation package provides a
structured reference for stakeholders and future
project maintainers.

| Document | Purpose |
|---|---|
| [INDEX.md](docs/INDEX.md) | Documentation catalogue |
| [MODEL_CARD.md](docs/MODEL_CARD.md) | Model characteristics and limitations |
| [DATA_CARD.md](docs/DATA_CARD.md) | Dataset characteristics and usage |
| [POLICIES.md](docs/POLICIES.md) | AI policies and standards |
| [GOVERNANCE.md](docs/GOVERNANCE.md) | Governance roles and procedures |
| [DECISION_LOG.md](docs/DECISION_LOG.md) | Governance decision records |
| [RISK_REGISTER.md](docs/RISK_REGISTER.md) | Risk assessment and mitigation |
| [SECURITY.md](docs/SECURITY.md) | Security and privacy controls |
| [MONITORING_PLAN.md](docs/MONITORING_PLAN.md) | Monitoring and maintenance |
| [RUNBOOK.md](docs/RUNBOOK.md) | System operation and troubleshooting |
| [RELEASE_NOTES.md](RELEASE_NOTES.md) | Model and release information |

The supporting documents should be reviewed and
updated whenever relevant system changes occur.

The documentation package complements the academic
reports prepared during Phases 1, 2, and 3.

---

## 19. Implementation Status

The following table distinguishes implemented
components from documented or pending activities.

| Component | Status |
|---|---|
| Data preparation | Implemented |
| Feature engineering | Implemented |
| Random Forest model | Implemented |
| Experimental evaluation | Completed in Phase 2 |
| Input validation | Implemented |
| Data leakage prevention | Implemented |
| Advisory prediction output | Implemented |
| Human review status | Implemented |
| Model integrity verification | Implemented |
| Trusted model manifest | Required; verify availability |
| Dataset checksum evidence | Available |
| Secret scanning evidence | Available |
| Dependency audit evidence | Available |
| Dependency version pinning | Implemented |
| Maintenance strategy | Defined |
| Automated drift monitoring | Backlog |
| Persistent human review log | Backlog |
| Acceptance Criteria v1.1 | Defined; synchronization required |
| Release Gate v2 | Defined; implementation update required |
| Governance framework | Defined and refined |
| Documentation package | Created; final review required |
| Repository protection | Requires configuration verification |
| Backup and recovery testing | Requires verification |
| Independent release approval | Pending |
| Industrial deployment | Out of scope |

This status table must be updated whenever new
implementation or verification evidence becomes available.

---

## 20. Troubleshooting

### 20.1 Dataset Files Not Found

Confirm that all three FD001 dataset files are located
inside:

```text
data/raw/
```

### 20.2 Model Manifest Not Found

Confirm that the following file exists:

```text
models/MANIFEST.json
```

Restore the trusted manifest or follow the controlled
manifest creation procedure described in Section 9.

Do not disable model integrity verification.

### 20.3 Model Integrity Verification Failed

Stop the prediction workflow.

Investigate whether:

- The model artifact was modified.
- The wrong model version was selected.
- The trusted manifest was modified.
- The artifact was corrupted during transfer.

Restore a trusted and verified model artifact.

### 20.4 ModuleNotFoundError

Confirm that the virtual environment is active
and install the required dependencies:

```bash
python -m pip install -r requirements-lock.txt
```

### 20.5 Scikit-learn Version Warning

The model artifact may have been serialized using
a different scikit-learn version.

Use the pinned project dependency configuration
and verify compatibility before loading the model.

### 20.6 Release Withheld

Review the individual release gate results.

Resolve failed technical checks and obtain the
required independent approval.

Do not bypass failed checks or modify approval
records without supporting evidence.

---

## 21. Expected Organizational Benefits

The proposed predictive maintenance approach
could support:

- Improved maintenance planning.
- Earlier identification of equipment degradation.
- Better maintenance prioritization.
- More efficient allocation of maintenance resources.
- Reduced unnecessary inspections.
- Risk-informed decision-making.
- Improved accountability and traceability.
- Controlled and reproducible AI system updates.

These are expected organizational benefits.

Actual industrial cost savings, equipment downtime
reductions, and failure prevention have not been
measured or demonstrated by this academic prototype.

---

## 22. Project Limitations

The project has the following limitations:

- The dataset contains simulated turbofan engine data.
- Evaluation is limited to the FD001 dataset.
- Real-world industrial validation has not been performed.
- Model overestimation remains a significant risk.
- Experimental alerts can miss near-failure engines.
- Some Phase 3 controls require further implementation.
- Automated operational monitoring is not fully integrated.
- Independent release approval remains pending.
- The prototype is not intended for autonomous control.
- The system is not certified for safety-critical operation.

All project results must be interpreted within
these limitations.

---

## 23. Future Improvements

Recommended future development activities include:

- Complete trusted model manifest management.
- Extend end-to-end security testing.
- Integrate automated dataset integrity verification.
- Implement Acceptance Criteria v1.1.
- Implement and test Release Gate v2.
- Implement persistent human review records.
- Implement automated feature and prediction drift monitoring.
- Verify repository branch protection.
- Verify backup and recovery procedures.
- Improve model uncertainty estimation.
- Evaluate additional C-MAPSS datasets.
- Investigate methods to reduce RUL overestimation.
- Conduct independent release review.
- Evaluate real-world applicability in a controlled
  research environment.

---

## 24. Final Release Status

**Model Version:** v0.1.0

**Release Classification:** Academic Prototype

**Current Release Status:** RELEASE WITHHELD

The model remains a release candidate until the
applicable technical, security, documentation,
and governance requirements have been satisfied.

Academic project completion does not constitute
industrial deployment approval.

The final release decision must be supported by
verified evidence and independent review.

---

## 25. References

1. NASA Prognostics Center of Excellence.
   C-MAPSS Turbofan Engine Degradation Simulation Dataset.

   https://www.nasa.gov/content/prognostics-center-of-excellence-data-set-repository/

2. National Institute of Standards and Technology.
   Artificial Intelligence Risk Management Framework
   (AI RMF 1.0).

   https://doi.org/10.6028/NIST.AI.100-1

3. Scikit-learn Documentation.

   https://scikit-learn.org/stable/

4. Python Documentation.

   https://docs.python.org/3/

5. Pytest Documentation.

   https://docs.pytest.org/

6. Gitleaks.

   https://github.com/gitleaks/gitleaks

7. Python Packaging Authority — pip-audit.

   https://github.com/pypa/pip-audit

8. Southern Alberta Institute of Technology (SAIT).
   Project Phase 1 — Design and Planning.

9. Southern Alberta Institute of Technology (SAIT).
   Project Phase 2 — Development and Implementation.

10. Southern Alberta Institute of Technology (SAIT).
    Project Phase 3 — Reflection and Finalization.

---

## 26. Academic Use Disclaimer

This project was developed for educational purposes
as part of the Integrated Artificial Intelligence
program at SAIT.

The predictions generated by this prototype are
advisory and must not be used as the sole basis
for maintenance, safety, operational, or
airworthiness decisions.

The project does not provide any guarantee of
performance on real industrial equipment.

---

**Southern Alberta Institute of Technology — SAIT**

**Integrated Artificial Intelligence**

**Group 07 — Phase 3: Reflection and Finalization**

**2026**
