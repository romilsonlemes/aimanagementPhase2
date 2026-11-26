# AI-Based Predictive Maintenance — NASA C-MAPSS FD001 (Phase 2)

Phase 2 (Development and Implementation) of an AI management project. It predicts the
**Remaining Useful Life (RUL)** of turbofan engines from the NASA C-MAPSS FD001 simulated
dataset and wraps the model in a small, governed workflow: data validation, engine-separated
evaluation, input checks, human review of each output, and a release gate.

> **Advisory prototype only.** The model is trained on *simulated* data. Its estimates are not
> service intervals and must be reviewed by a qualified person before anyone acts on them.

---

## Contents

- [Results at a glance](#results-at-a-glance)
- [Project structure](#project-structure)
- [Requirements](#requirements)
- [Setup](#setup)
- [Data](#data)
- [How to run](#how-to-run)
- [Method](#method)
- [Prototype output](#prototype-output)
- [Governance and release gate](#governance-and-release-gate)
- [Known limitations](#known-limitations)

---

## Results at a glance

Selected model: **Random Forest + rolling (5-cycle) features**, model version `v0.1.0` (candidate).

| Data set | Model | MAE | RMSE | Overestimation rate |
|---|---|---:|---:|---:|
| Validation (20 held-out engines) | Constant baseline | 36.9 | 41.7 | 42.8% |
| Validation (20 held-out engines) | **RF rolling** | **11.5** | **16.3** | 37.5% |
| Official test (100 engines) | Constant baseline | 35.9 | 43.1 | 50.0% |
| Official test (100 engines) | **RF rolling** | **13.5** | **18.6** | 59.0% |

All values are in cycles. The source is `reports/results.json`. With an alert threshold of
RUL ≤ 30 cycles on the test set, the model gives TP = 17, FP = 1, FN = 8 and TN = 74.

---

## Project structure

```
cmapss_phase2/
├── data/raw/                    # FD001 input files (not committed, see "Data")
├── src/
│   ├── data_utils.py            # loading, validation, RUL target (cap = 125)
│   ├── features.py              # current values + rolling mean/std (past cycles only)
│   ├── metrics.py               # MAE, RMSE, signed error, overestimation, NASA score
│   ├── run_experiments.py       # split, baseline, candidates, CV, final test, saves artefacts
│   ├── predict.py               # prototype: input checks -> score -> human-review record
│   ├── make_figures.py          # report figures (fig1-fig6)
│   └── release_gate.py          # joint performance + policy gate
├── tests/test_input_checks.py   # input validation and leakage tests (pytest)
├── models/rul_model_v0.1.0.joblib
├── reports/
│   ├── results.json             # all metrics
│   ├── prototype_output.csv     # one scored/rejected record per test engine
│   ├── *.npy                    # saved validation/test predictions
│   └── figures/                 # fig1_rul_target.png ... fig6_workflow.png
├── acceptance_criteria.json     # performance threshold for the release gate
├── policy_checklist.json        # governance checks for the release gate
├── RELEASE_NOTES.md
└── requirements.txt
```

---

## Requirements

- **Python 3.12, installed and managed by [uv](https://docs.astral.sh/uv/).** This project uses
  uv as its Python and environment manager. uv installs Python 3.12 itself, so you do not need
  the system Python or a Python from Homebrew, MacPorts or python.org. Python 3.9/3.10 are
  **not** supported, because scikit-learn 1.9 needs Python ≥ 3.11.
- **scikit-learn 1.9.1**: the saved model `models/rul_model_v0.1.0.joblib` was created with
  this version. Use the same version to load it without errors or version warnings. A
  different version means you must rerun `run_experiments.py` to rebuild the model.
- numpy, pandas, matplotlib, joblib, pytest (see `requirements.txt`).
- About 1 GB of free RAM. The run takes a few minutes on a laptop, because Random Forest
  cross-validation uses most of that time.

---

## Setup

This project uses **uv** to install Python 3.12, create the virtual environment and install
the packages. The install commands below come from the official uv guide:
<https://docs.astral.sh/uv/getting-started/installation/>.

### 1. Install uv

**macOS / Linux (standalone installer, recommended):**

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

If `curl` is not available, use `wget`:

```bash
wget -qO- https://astral.sh/uv/install.sh | sh
```

**Windows (PowerShell, standalone installer):**

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

The `-ExecutionPolicy ByPass` option lets PowerShell run a script downloaded from the
internet.

**Other install methods:**

| Method | Command |
|---|---|
| Homebrew (macOS) | `brew install uv` |
| MacPorts (macOS) | `sudo port install uv` |
| WinGet (Windows) | `winget install --id=astral-sh.uv -e` |
| Scoop (Windows) | `scoop install main/uv` |
| pipx (any OS) | `pipx install uv` |
| pip (any OS) | `pip install uv` |

> Before you run an install script, you can read it first:
> `curl -LsSf https://astral.sh/uv/install.sh | less` (macOS/Linux) or
> `powershell -c "irm https://astral.sh/uv/install.ps1 | more"` (Windows).

Open a new terminal after installing, then check that uv works:

```bash
uv --version
```

**Optional: shell autocompletion** (restart the shell afterwards):

```bash
echo 'eval "$(uv generate-shell-completion zsh)"' >> ~/.zshrc    # zsh (macOS default)
echo 'eval "$(uv generate-shell-completion bash)"' >> ~/.bashrc  # bash
```

**Updating uv:** if you used the standalone installer, run `uv self update`. If you used
another method (Homebrew, pip, WinGet, ...), update uv with that tool, for example
`brew upgrade uv` or `pip install --upgrade uv`.

### 2. Install Python 3.12 and create the environment

Run all commands from the `cmapss_phase2/` folder. The scripts use relative paths such as
`data/raw/` and `reports/`.

This project's virtual environment is named **`.venv312`**. It was created with uv using
Python 3.12:

```bash
cd cmapss_phase2
uv python install 3.12            # optional: uv also downloads 3.12 on demand
uv venv --python=3.12 .venv312    # creates the .venv312 environment with Python 3.12
```

### 3. Activate the environment

**macOS / Linux:**

```bash
source .venv312/bin/activate
```

**Windows (Command Prompt):**

```bat
cd .venv312\Scripts\
activate.bat
cd ..\..
```

The last command, `cd ..\..`, takes you back to the project root folder (`cmapss_phase2/`).

After activation, the prompt starts with `(.venv312)`. To leave the environment, run
`deactivate`.

### 4. Install the packages

With the environment active, go to the project root folder (`cmapss_phase2/`) and run:

```bash
uv pip install -r requirements.txt
```

> **Note:** `requirements.txt` does not pin versions. The saved model was built with
> scikit-learn 1.9.1, so check the installed version (see below). If it is different, install
> that version with `uv pip install "scikit-learn==1.9.1"` or rebuild the model with
> `python src/run_experiments.py`.

Check the setup:

```bash
python --version                                        # Python 3.12.x
python -c "import sklearn; print(sklearn.__version__)"  # 1.9.1
uv python list                                          # Python versions uv can see
```

> `.venv312/` is listed in `.gitignore`, so the environment is not committed.

---

## Data

The dataset is not committed (`data/raw/` is in `.gitignore`). Download the **NASA C-MAPSS
Turbofan Engine Degradation Simulation** dataset from the NASA Prognostics Data Repository
and copy these three files into `data/raw/`:

| File | Contents |
|---|---|
| `train_FD001.txt` | 100 engines run to failure (20,631 rows) |
| `test_FD001.txt` | 100 engines with histories cut before failure (13,096 rows) |
| `RUL_FD001.txt` | true RUL for each test engine at its last observed cycle |

Each row holds `unit, cycle, setting_1..3, s1..s21`, separated by spaces and with no header.
FD001 has one operating condition and one fault mode (HPC degradation).

---

## How to run

Activate `.venv312` (see [Setup](#setup)), then run these steps in order from the
`cmapss_phase2/` folder:

| # | Command | What it does | Output |
|---|---|---|---|
| 1 | `python src/run_experiments.py` | Validates data, builds the RUL target, splits by engine, trains and compares candidates, runs 5-fold grouped CV, selects the model on validation RMSE, freezes it and tests it once | `models/rul_model_v0.1.0.joblib`, `reports/results.json`, `reports/*.npy` |
| 2 | `python src/predict.py` | Runs the prototype on each test engine: checks the input, scores it, and adds the notice and review fields | `reports/prototype_output.csv` |
| 3 | `pytest tests -v` | Checks how invalid input is handled and that no engine appears in both train and validation | test report |
| 4 | `python src/make_figures.py` | Builds the report figures | `reports/figures/fig1..fig6.png` |
| 5 | `python src/release_gate.py` | Checks the performance criteria and policy items together | `RELEASE APPROVED` (exit 0) or `RELEASE WITHHELD` (exit 1) |

Steps 2–5 use the model and `results.json` from step 1. The tests also need the raw data
files in `data/raw/`.

### Before you start

1. The three FD001 files are in `data/raw/` (see [Data](#data)).
2. The `.venv312` environment is active and the packages are installed (see [Setup](#setup)).
3. Your terminal is in the **`cmapss_phase2/`** folder. Every script uses relative paths
   (`data/raw/`, `models/`, `reports/`) and fails if you start it from another folder.

### Step 1 — Train, validate and test

```bash
python src/run_experiments.py
```

- Checks the data, splits the engines 80/20 for training and validation (seed 42), trains the
  baseline and the Ridge and Random Forest candidates, runs the 5-fold grouped
  cross-validation, selects the best model and tests it **once** on the official test set.
- Creates `models/rul_model_v0.1.0.joblib`, `reports/results.json` and `reports/*.npy`.
- Expected result: the selected model is `RandomForest|rolling`, with validation RMSE ≈ 16.3
  and test RMSE ≈ 18.6.
- Takes a few minutes. Most of that time is the Random Forest cross-validation.

### Step 2 — Run the prototype

```bash
python src/predict.py
```

- Checks the input of each test engine, then scores it with the status
  `PENDING_HUMAN_REVIEW`.
- Creates `reports/prototype_output.csv`.
- Expected result: the first 8 records are printed, followed by the count `SCORED 100`.

### Step 3 — Run the automatic tests

```bash
pytest tests -v
```

- Expected result: **7 tests pass**. They cover valid input, a missing column, a missing
  value, a short history, an out-of-range value, the review fields, and no engine leakage
  between training and validation.

### Step 4 — Build the report figures (optional)

```bash
python src/make_figures.py
```

- Creates `reports/figures/fig1_rul_target.png` … `fig6_workflow.png` and prints `ok`.
- Appendix C of the Phase 2 report does not list this step, but it builds the figures used in
  the report.

### Step 5 — Run the release gate

```bash
python src/release_gate.py
```

- Expected result: every check prints `PASS` except `FAIL  independent reviewer approved`. The
  last line is **`RELEASE WITHHELD`** and the exit code is 1.
- **This is the correct result for Phase 2.** The release stays blocked until an independent
  reviewer approves it.
- After the review, set `"independent_reviewer_approved": true` in `policy_checklist.json` and
  run the gate again. It should then print `RELEASE APPROVED`.

### Shortcut: check the results without retraining

The model and `results.json` are already in the repository, so you can skip Step 1 and run
only Steps 2, 3 and 5. For this shortcut:

- the FD001 files must still be in `data/raw/`;
- the installed scikit-learn must be **1.9.1**, the version that saved the model. Check it
  with:

  ```bash
  python -c "import sklearn; print(sklearn.__version__)"
  ```

The random seed is fixed at 42, so rerunning Step 1 should give the same numbers.

---

## Method

1. **Data validation** (`data_utils.validate`): counts rows and engines and checks for missing
   values, duplicate rows and cycle gaps. FD001 has none.
2. **Target**: `RUL = last cycle − current cycle`, **capped at 125** (piecewise-linear target).
   The cap is used for training only. The test set is scored against both the official RUL
   and the capped RUL.
3. **Sensor selection**: drops constant or near-constant sensors (≤ 5 distinct values):
   `s1, s5, s6, s10, s16, s18, s19`. Keeps 14 sensors and 3 settings.
4. **Features** (`features.make_features`): current-cycle values. The *rolling* set adds the
   mean and standard deviation of the last 5 cycles per engine. Only current and past cycles
   are used, so no future information leaks in.
5. **Split**: `GroupShuffleSplit` by engine (80 train / 20 validation engines, seed 42). The
   code asserts that no engine is shared.
6. **Candidates**: a constant baseline, Ridge (scaled) and Random Forest (200 trees,
   `min_samples_leaf=5`, `max_features=0.5`), each with the *current* and *rolling* feature
   sets. A 5-fold `GroupKFold` cross-validation confirms the ranking.
7. **Selection and freeze**: the lowest validation RMSE wins. The winner is refit on all 100
   training engines and evaluated **once** on the official test set, at each engine's last
   observed cycle.
8. **Metrics** (`metrics.py`): MAE, RMSE, mean signed error (prediction − truth, so positive
   means overestimated), overestimation rate and size, and the asymmetric PHM08 NASA score,
   which penalises late predictions more.

---

## Prototype output

`predict.py` handles each engine history like this:

- **Rejects** it (`status = REJECTED` with reasons) when columns are missing, values are
  missing, the history is shorter than 30 cycles, or a sensor or setting falls outside the
  training range ± 25%.
- Otherwise **scores** it (`status = SCORED`) and returns `estimated_RUL_cycles`, clipped to
  0–125, plus `model_version`, `review_status = PENDING_HUMAN_REVIEW`, an advisory `notice`
  and a `timestamp`.

No automatic maintenance action is taken. Every scored record waits for human review.

---

## Governance and release gate

`release_gate.py` approves a release only when **all** of these checks pass:

| Check | Source |
|---|---|
| Validation RMSE ≤ 50% of the constant baseline | `results.json` + `acceptance_criteria.json` |
| Test RMSE ≤ 50% of the constant baseline | `results.json` + `acceptance_criteria.json` |
| Overestimation and per-engine analysis reported | `policy_checklist.json` |
| No engine shared between train and validation | `policy_checklist.json` |
| Disclaimer shown in output | `policy_checklist.json` |
| Invalid-input tests passed | `policy_checklist.json` |
| Release note written | `policy_checklist.json` |
| Independent reviewer approved | `policy_checklist.json` |

Current status: the performance checks pass, but **`independent_reviewer_approved` is
`false`**. The gate therefore prints `RELEASE WITHHELD` and model `v0.1.0` stays a
**candidate** (see `RELEASE_NOTES.md`). A reviewer who is not the developer must set this
item to `true` after their review.

---

## Known limitations

- The data is simulated (FD001: one operating condition, one fault mode). The results do not
  carry over to real engines without new data and new validation.
- The model **overestimates RUL on 59% of the test engines** (mean +13.9 cycles, max +58.3).
  An overestimate is the unsafe direction, because it suggests more life remains than really
  does.
- At the 30-cycle alert threshold, 8 of the 25 engines close to failure were missed (FN).
- Predictions are capped at 125 cycles, so the model cannot tell apart engines that are far
  from failure.
- The model file is large (~50 MB) and depends on the scikit-learn version (see
  [Requirements](#requirements)).
