# Release notes - model v0.1.0 (candidate)
- Model: Random Forest Regressor, current + rolling (5-cycle) features, RUL cap 125, seed 42.
- Trained on all 100 FD001 training engines; selected on the engine-separated validation split.
- Known limitation: simulated data; test set shows 59% overestimation rate (mean +13.9 cycles).
- Status: candidate. Needs independent reviewer approval before it is called the approved version.
