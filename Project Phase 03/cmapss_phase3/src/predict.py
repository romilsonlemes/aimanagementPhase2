
"""
Predictive Maintenance Prototype - NASA C-MAPSS FD001.

Validate input history, verify model artifact integrity,
generate Remaining Useful Life (RUL) estimates, and
prepare prediction results for qualified human review.
"""

import datetime as dt
import sys
from pathlib import Path

import joblib
import numpy as np
import pandas as pd


# ---------------------------------------------------------
# Project paths
# ---------------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parent.parent

sys.path.insert(0, str(PROJECT_ROOT))
sys.path.insert(0, str(PROJECT_ROOT / "src"))

from data_utils import SENSORS, SETTINGS, load_raw
from features import make_features


# ---------------------------------------------------------
# Model configuration
# ---------------------------------------------------------

MODEL_VERSION = "v0.1.0"

MODEL_PATH = (
    PROJECT_ROOT / "models" /
    f"rul_model_{MODEL_VERSION}.joblib"
)

MANIFEST_PATH = (
    PROJECT_ROOT / "models" / "MANIFEST.json"
)

TRAIN_PATH = (
    PROJECT_ROOT / "data" / "raw" / "train_FD001.txt"
)

TEST_PATH = (
    PROJECT_ROOT / "data" / "raw" / "test_FD001.txt"
)

OUTPUT_PATH = (
    PROJECT_ROOT / "reports" / "prototype_output.csv"
)

NOTICE = (
    "Advisory estimate from a model trained on simulated "
    "NASA C-MAPSS FD001 data. "
    "It is not a service interval and requires "
    "qualified human review."
)

MIN_CYCLES = 30

# Expected sensor and operational setting ranges.
RANGES = {}


# ---------------------------------------------------------
# Build expected input ranges
# ---------------------------------------------------------

def build_ranges(train_df, margin=0.25):
    """
    Calculate expected sensor and operational setting ranges
    using training data and a configurable safety margin.
    """

    for c in SENSORS + SETTINGS:

        lo = train_df[c].min()
        hi = train_df[c].max()

        pad = (hi - lo) * margin

        RANGES[c] = (lo - pad, hi + pad)


# ---------------------------------------------------------
# Input validation
# ---------------------------------------------------------

def check_input(hist, sensors):
    """
    Return a list of input validation problems.

    An empty list indicates that the engine history
    satisfies the implemented input validation rules.
    """

    problems = []

    need = ["unit", "cycle"] + SETTINGS + sensors

    missing = [
        c for c in need
        if c not in hist.columns
    ]

    if missing:
        return [f"missing columns: {missing}"]

    if hist[need].isna().any().any():
        problems.append("missing values")

    if len(hist) < MIN_CYCLES:
        problems.append(
            f"history too short "
            f"({len(hist)} < {MIN_CYCLES} cycles)"
        )

    for c in sensors + SETTINGS:

        if c in RANGES:

            lower, upper = RANGES[c]

            outside_range = (
                (hist[c] < lower) |
                (hist[c] > upper)
            ).any()

            if outside_range:
                problems.append(
                    f"{c} out of expected range"
                )

    return problems


# ---------------------------------------------------------
# Security control: model artifact integrity
# ---------------------------------------------------------

def load_verified_model():
    """
    Verify the SHA-256 integrity of the model artifact
    before deserialization.

    Prediction execution must stop if the model artifact
    or its integrity manifest cannot be verified.
    """

    from security.artifact_integrity import verify_model

    print("[SECURITY] Verifying model artifact integrity...")
    print(f"[SECURITY] Model: {MODEL_PATH.name}")

    if not MODEL_PATH.is_file():
        raise FileNotFoundError(
            f"Model artifact not found: {MODEL_PATH}"
        )

    if not MANIFEST_PATH.is_file():
        raise FileNotFoundError(
            f"Integrity manifest not found: {MANIFEST_PATH}"
        )

    verification_result = verify_model(
        str(MODEL_PATH),
        str(MANIFEST_PATH)
    )

    # Support verification functions that return False
    # instead of raising an exception.
    if verification_result is False:
        raise RuntimeError(
            "Model artifact integrity verification failed."
        )

    print("[SECURITY] Model artifact integrity verified.")
    print("[SECURITY] Loading verified model artifact...")

    # Deserialize only after successful verification.
    artifact = joblib.load(MODEL_PATH)

    print("[SECURITY] Model artifact loaded successfully.")

    return artifact


# ---------------------------------------------------------
# Engine scoring
# ---------------------------------------------------------

def score_engine(hist, artifact):
    """
    Validate engine history and generate an advisory
    Remaining Useful Life (RUL) prediction.
    """

    problems = check_input(
        hist,
        artifact["sensors"]
    )

    if problems:
        return {
            "status": "REJECTED",
            "reasons": problems,
            "model_version": MODEL_VERSION
        }

    f = make_features(
        hist,
        artifact["sensors"],
        artifact["settings"],
        use_window=artifact["use_window"]
    )

    row = f.tail(1)[artifact["features"]]

    rul = float(
        np.clip(
            artifact["model"].predict(row)[0],
            0,
            artifact["rul_cap"]
        )
    )

    return {
        "status": "SCORED",
        "unit": int(hist["unit"].iloc[0]),
        "cycles_observed": int(len(hist)),
        "estimated_RUL_cycles": round(rul, 1),
        "model_version": MODEL_VERSION,
        "review_status": "PENDING_HUMAN_REVIEW",
        "notice": NOTICE,
        "timestamp": dt.datetime.now().isoformat(
            timespec="seconds"
        )
    }


# ---------------------------------------------------------
# Main execution workflow
# ---------------------------------------------------------

def main():

    print("=" * 65)
    print("NASA C-MAPSS Predictive Maintenance Prototype")
    print(f"Model version: {MODEL_VERSION}")
    print("=" * 65)

    # Step 1: Verify and load the model artifact.
    try:

        art = load_verified_model()

    except Exception as exc:

        print(
            f"[SECURITY ERROR] {exc}",
            file=sys.stderr
        )

        print(
            "[SECURITY] Prediction execution aborted.",
            file=sys.stderr
        )

        print(
            "[SECURITY] No new predictions were generated.",
            file=sys.stderr
        )

        return 1

    # Step 2: Load training data and build expected ranges.
    print("[INFO] Loading training dataset...")

    train = load_raw(str(TRAIN_PATH))

    build_ranges(train)

    # Step 3: Load test dataset.
    print("[INFO] Loading test dataset...")

    test = load_raw(str(TEST_PATH))

    # Step 4: Generate advisory predictions.
    print("[INFO] Generating engine predictions...")

    rows = [
        score_engine(g, art)
        for _, g in test.groupby("unit")
    ]

    out = pd.DataFrame(rows)

    # Step 5: Export prediction results.
    OUTPUT_PATH.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    out.to_csv(
        OUTPUT_PATH,
        index=False
    )

    # Step 6: Display execution summary.
    print("\n" + "=" * 65)
    print("PREDICTION RESULTS")
    print("=" * 65)

    print(out.head(8).to_string())

    print("\nPrediction status summary:")
    print(out["status"].value_counts())

    print(f"\n[INFO] Results saved to: {OUTPUT_PATH}")

    print(
        "[INFO] Predictions require qualified human review."
    )

    return 0


if __name__ == "__main__":
    sys.exit(main())
