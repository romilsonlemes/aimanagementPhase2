# Model card

**Project:** NASA C-MAPSS FD001 predictive maintenance — Group 07  
**Owner:** Angel  
**Review:** Each release  
**Status:** Phase 3 documentation draft; team review required. Candidate v0.1.0 remains release withheld.

## Model specification

Short forms of the model card and the dataset card to be kept in docs/. All values come from Phase 2.

Model card

| Item | Description |
| --- | --- |
| Model | Random Forest Regressor, version v0.1.0 (candidate, release withheld pending independent approval). |
| Intended use | Advisory estimate of remaining useful life in cycles for simulated turbofan engines, reviewed by a person. |
| Out of scope | Real engines, safety or airworthiness decisions, automatic control, personal data. |
| Inputs | 14 sensors (s2, s3, s4, s7, s8, s9, s11, s12, s13, s14, s15, s17, s20, s21) and 3 operating settings at the current cycle, plus the mean and spread of each sensor over the last five cycles. Engine number and cycle number are not inputs. |
| Target | RUL in cycles, capped at 125 for training. Predictions are limited to 0 to 125. |
| Settings | 200 trees, at least 5 rows per leaf, half of the features at each split, seed 42. Training on 100 engines for the final model. |
| Evaluation | Validation on 20 engines (80 for training), five-fold cross-validation grouped by engine, one final test on 100 official test engines. |
| Test results | MAE 13.5, RMSE 18.6, mean signed error +2.9 cycles. Overestimated 59% of engines (mean 13.9, largest 58.3). Within 10 cycles for 54 engines and within 20 for 71. NASA scoring function 990. Against official RUL capped at 125: MAE 12.4, RMSE 17.6. |
| Alert experiment | 30-cycle threshold: accuracy 91%, precision 94.4%, recall 68%, F1 79.1%. Experimental setting, not a safety limit. |
| Known limits | Late-life estimates more accurate than early-life. Cannot predict above 125. Official test labels were used once. Simulated data, one operating condition and one fault mode. |
| Environment | Python with pandas, scikit-learn, matplotlib, joblib and pytest. Exact versions to be recorded in requirements.txt. |

## Release evidence
Record artifact SHA-256, trusted manifest, Git commit, exact Python and package versions, independent review and gate output before approval. No operational use. See [security](SECURITY.md) and [policies](POLICIES.md).
